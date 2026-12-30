"""Small tests for SQL parsing, provenance failure and affinity sentinels."""
import io
from decimal import Decimal
import unittest
from unittest.mock import patch

import extract_profaff as parser


class ParserTests(unittest.TestCase):
    def test_strings_commas_escapes_null_and_decimal_lexemes(self):
        source = r"('O\'Brien, PDZ','C:\\lab',NULL,-0.00000000,1e-8,'it''s');"
        self.assertEqual(list(parser.tuples(source, 0)), [["O'Brien, PDZ", "C:\\lab", None, "-0.00000000", "1e-8", "it's"]])

    def test_explicit_reordered_columns(self):
        columns = sorted(parser.REQUIRED)
        create = "CREATE TABLE `PDZPBM` (\n" + ",\n".join("  `" + name + "` varchar(99)" for name in columns) + "\n);\n"
        order = list(reversed(columns))
        source = create + "INSERT INTO `PDZPBM` (" + ",".join("`" + name + "`" for name in order) + ") VALUES (" + ",".join("'" + name + "'" for name in order) + ");\n"
        discovered = parser.schema_columns(source, "PDZPBM")
        row, locator = next(parser.table_rows(source, "PDZPBM", discovered))
        self.assertEqual(row, {name: name for name in columns})
        self.assertEqual(locator, {"insert": 1, "tuple": 1})

    def test_refuses_expressions_and_truncated_input(self):
        for source in ["(1+2);", "('truncated);", "(1)"]:
            with self.subTest(source=source), self.assertRaises(ValueError):
                list(parser.tuples(source, 0))

    def test_zero_is_not_a_measured_molar_affinity(self):
        row = {"DAPF_BI_norm_aver": "0.05000000", "DAPF_PEPconv_uM": "18.00000000",
               "COMP_neglogKd": "0.00000000", "DAPF_neglogKd": "0.00000000"}
        output = parser.derive(row, Decimal("0.05"), Decimal("4"))
        self.assertEqual(output["DAPF_BI_relation_to_threshold"], "equal")
        self.assertIsNone(output["COMP_Kd_uM_from_nonzero_pKd"])
        self.assertNotIn("DAPF_pKd_from_BI_Eq2", output)

    def test_hash_mismatch_stops_source_acceptance(self):
        class Response(io.BytesIO):
            status = 200
        with patch("extract_profaff.urllib.request.urlopen", return_value=Response(b"bad")):
            with self.assertRaisesRegex(ValueError, "SHA256 mismatch"):
                parser.load_source({"url": "https://example.invalid/data", "bytes": 3, "sha256": "0" * 64})

    def test_known_mass_action_unit_conversion(self):
        row = {"DAPF_BI_norm_aver": "0.5", "DAPF_PEPconv_uM": "18",
               "COMP_neglogKd": "5", "DAPF_neglogKd": "4.795880017344075"}
        output = parser.derive(row, Decimal("0.05"), Decimal("4"))
        self.assertEqual(output["DAPF_Kd_uM_from_BI_Eq2"], "16")
        self.assertEqual(output["COMP_Kd_uM_from_nonzero_pKd"], "10")

    def test_null_composite_method_in_another_input(self):
        columns = sorted(parser.REQUIRED)
        values = {"PDZ": "DOMAIN", "PBM": "OTHER", "PBM_uniprot": "OTHER_ID",
                  "DAPF_BI_norm_aver": "0.01", "DAPF_n": "1", "DAPF_PEPconv_uM": "18",
                  "DAPF_neglogKd": "0", "COMP_neglogKd": "0", "COMP_method": None}
        source = "CREATE TABLE `PDZPBM` (\n" + ",\n".join("  `" + name + "` varchar(99)" for name in columns) + "\n);\n"
        source += "INSERT INTO `PDZPBM` VALUES (" + ",".join("NULL" if values[name] is None else "'" + values[name] + "'" for name in columns) + ");\n"
        output = parser.extract(source, {}, "PDZPBM", "OTHER", "OTHER_ID", Decimal("0.05"), Decimal("4"))
        self.assertEqual(output["counts"]["COMP_methods"], {"NULL": 1})


if __name__ == "__main__":
    unittest.main()
