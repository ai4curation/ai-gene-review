from __future__ import annotations

import re
import sys
from datetime import (
    date,
    datetime,
    time
)
from decimal import Decimal
from enum import Enum
from typing import (
    Any,
    ClassVar,
    Literal,
    Optional,
    Union
)

from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
    RootModel,
    SerializationInfo,
    SerializerFunctionWrapHandler,
    field_validator,
    model_serializer
)


metamodel_version = "1.7.0"
version = "None"


class ConfiguredBaseModel(BaseModel):
    model_config = ConfigDict(
        serialize_by_alias = True,
        validate_by_name = True,
        validate_assignment = True,
        validate_default = True,
        extra = "forbid",
        arbitrary_types_allowed = True,
        use_enum_values = True,
        strict = False,
    )





class LinkMLMeta(RootModel):
    root: dict[str, Any] = {}
    model_config = ConfigDict(frozen=True)

    def __getattr__(self, key:str):
        return getattr(self.root, key)

    def __getitem__(self, key:str):
        return self.root[key]

    def __setitem__(self, key:str, value):
        self.root[key] = value

    def __contains__(self, key:str) -> bool:
        return key in self.root


linkml_meta = LinkMLMeta({'default_prefix': 'gene_review',
     'default_range': 'string',
     'description': 'Schema for gene curation Top level entity is a GeneReview, '
                    'which is about a single gene (and its equivalent swiss-prot '
                    'entry). It contains a high level summary of the gene, plus a '
                    'review of all existing annotations. It also contains a list '
                    'of core functions, which are GO-CAM-like annotons describing '
                    'the core evolved functions of the gene.',
     'id': 'https://ai4curation.io/ai-gene-review',
     'imports': ['linkml:types', 'evidence'],
     'name': 'gene_review',
     'prefixes': {'ECO': {'prefix_prefix': 'ECO',
                          'prefix_reference': 'http://purl.obolibrary.org/obo/ECO_'},
                  'IAO': {'prefix_prefix': 'IAO',
                          'prefix_reference': 'http://purl.obolibrary.org/obo/IAO_'},
                  'SO': {'prefix_prefix': 'SO',
                         'prefix_reference': 'http://purl.obolibrary.org/obo/SO_'},
                  'dcat': {'prefix_prefix': 'dcat',
                           'prefix_reference': 'http://www.w3.org/ns/dcat#'},
                  'dcterms': {'prefix_prefix': 'dcterms',
                              'prefix_reference': 'http://purl.org/dc/terms/'},
                  'gene_review': {'prefix_prefix': 'gene_review',
                                  'prefix_reference': 'https://w3id.org/ai4curation/gene_review/'},
                  'kgcl': {'prefix_prefix': 'kgcl',
                           'prefix_reference': 'http://w3id.org/kgcl/'},
                  'linkml': {'prefix_prefix': 'linkml',
                             'prefix_reference': 'https://w3id.org/linkml/'},
                  'oa': {'prefix_prefix': 'oa',
                         'prefix_reference': 'http://www.w3.org/ns/oa#'},
                  'owl': {'prefix_prefix': 'owl',
                          'prefix_reference': 'http://www.w3.org/2002/07/owl#'},
                  'rdf': {'prefix_prefix': 'rdf',
                          'prefix_reference': 'http://www.w3.org/1999/02/22-rdf-syntax-ns#'},
                  'rdfs': {'prefix_prefix': 'rdfs',
                           'prefix_reference': 'http://www.w3.org/2000/01/rdf-schema#'},
                  'skos': {'prefix_prefix': 'skos',
                           'prefix_reference': 'http://www.w3.org/2004/02/skos/core#'},
                  'xsd': {'prefix_prefix': 'xsd',
                          'prefix_reference': 'http://www.w3.org/2001/XMLSchema#'}},
     'source_file': 'src/ai_gene_review/schema/gene_review.yaml'} )

class SupportRoleEnum(str, Enum):
    """
    Why a quote is cited for the claim it sits under.
    """
    SUPPORTS = "SUPPORTS"
    """
    Evidence for the term. The default when `support_role` is absent.
    """
    CONSISTENT_WITH = "CONSISTENT_WITH"
    """
    The source agrees with the term but is not evidence for it, for example a UniProt protein name, keyword or ARBA statement that restates the annotation. Never counts as evidence.
    """
    CONTRADICTS = "CONTRADICTS"
    """
    Stands against the annotated term: counter-evidence, or the keyword or ARBA line a wrong or over-propagated annotation rests on. Counts as evidence where the verdict stands against the term: on an ordinary row when the verdict rejects the term as written (REMOVE, MARK_AS_OVER_ANNOTATED, MODIFY); on a NOT (negated) row, whose claim is the opposite of its term, unless the verdict withdraws the negation (REMOVE, MARK_AS_OVER_ANNOTATED).
    """


class ManuscriptSection(str, Enum):
    """
    Sections of a scientific manuscript or publication
    """
    TITLE = "TITLE"
    """
    Title section
    """
    ABSTRACT = "ABSTRACT"
    """
    Abstract
    """
    KEYWORDS = "KEYWORDS"
    """
    Keywords
    """
    INTRODUCTION = "INTRODUCTION"
    """
    Introduction/Background
    """
    LITERATURE_REVIEW = "LITERATURE_REVIEW"
    """
    Literature review
    """
    METHODS = "METHODS"
    """
    Methods/Materials and Methods
    """
    RESULTS = "RESULTS"
    """
    Results
    """
    DISCUSSION = "DISCUSSION"
    """
    Discussion
    """
    CONCLUSIONS = "CONCLUSIONS"
    """
    Conclusions
    """
    APPENDICES = "APPENDICES"
    """
    Appendices
    """
    SUPPLEMENTARY_MATERIAL = "SUPPLEMENTARY_MATERIAL"
    """
    Supplementary material
    """
    DATABASE_ENTRY = "DATABASE_ENTRY"
    """
    Database entry
    """
    OTHER = "OTHER"
    """
    Other main text section
    """


class FullTextRequestReason(str, Enum):
    """
    Why a claim needs someone with the full text.
    """
    VERIFY_SNIPPET_IN_CONTEXT = "VERIFY_SNIPPET_IN_CONTEXT"
    """
    The quote is believed to come from the full text, which the repository does not hold; check it there, in context.
    """
    FIND_SUPPORT = "FIND_SUPPORT"
    """
    The claim needs a supporting quote from the full text, for example because the current quote is not in the paper.
    """
    CHECK_FIGURES_TABLES = "CHECK_FIGURES_TABLES"
    """
    The claim rests on figures, tables or supplementary data.
    """


class FullTextRequestStatus(str, Enum):
    """
    Stored states of a full-text request. Resolved is never stored: a request is resolved when its quote exactly matches a signed excerpt, or (for VERIFY_SNIPPET_IN_CONTEXT only) validates against cached full text.
    """
    OPEN = "OPEN"
    """
    Not yet resolved; tools may keep trying to obtain the full text.
    """
    UNOBTAINABLE = "UNOBTAINABLE"
    """
    Someone tried and could not obtain the full text; tools stop retrying.
    """


class AlternativeRecordRelationshipEnum(str, Enum):
    REFERENCE_PROTEOME_LOCUS_COUNTERPART = "REFERENCE_PROTEOME_LOCUS_COUNTERPART"
    """
    A supported counterpart at the same gene locus whose protein function or integrity differs, for example an inactive reference-strain allele of an experimentally characterized active protein. Does not assert functional equivalence or permit automatic GO annotation transfer.
    """
    REFERENCE_PROTEOME_CANDIDATE = "REFERENCE_PROTEOME_CANDIDATE"
    """
    A plausible counterpart in a specified reference proteome whose locus or protein equivalence remains unresolved. This is a candidate for further investigation, not an asserted equivalent, alias, or GO-transfer target.
    """
    REFERENCE_PROTEOME_EQUIVALENT = "REFERENCE_PROTEOME_EQUIVALENT"
    """
    Manually assessed equivalent representation of the reviewed protein in a specified reference proteome. Retain the review's preferred accession; this relationship does not assert record merging or automatic GO transfer.
    """


class AlternativeRecordEvidenceTypeEnum(str, Enum):
    PROTEOME_SEARCH = "PROTEOME_SEARCH"
    """
    A documented search of specified reference proteomes, including competing or absent matches and search limitations.
    """
    SEQUENCE_COMPARISON = "SEQUENCE_COMPARISON"
    """
    Direct sequence comparison or a shared UniParc sequence identity.
    """
    LOCUS_MAPPING = "LOCUS_MAPPING"
    """
    Evidence that the records map to the corresponding genomic locus.
    """
    PROTEOME_MEMBERSHIP = "PROTEOME_MEMBERSHIP"
    """
    Evidence of membership in the specified reference proteome.
    """
    RECORD_HISTORY = "RECORD_HISTORY"
    """
    Historical accession, sequence, or proteome-membership observations, such as versioned UniSave records.
    """
    CURATION_CONTEXT = "CURATION_CONTEXT"
    """
    Qualitative context such as source cultivar, hybrid origin, provenance, or curator explanation.
    """


class ReferenceProteomeAssessmentStatusEnum(str, Enum):
    NO_SUPPORTED_COUNTERPART = "NO_SUPPORTED_COUNTERPART"
    """
    No counterpart sufficiently supported for a relationship was identified in the documented search; not proof of genomic absence.
    """


class OntologyChangeOriginEnum(str, Enum):
    """
    Who wants an ontology change. The distinction decides what work the record implies and which report it belongs in, and it is not recoverable from the other fields: a well-argued obsoletion looks the same whether we thought of it or read it on a tracker.
    """
    SELF_PROPOSED = "SELF_PROPOSED"
    """
    This repository is asking the ontology to make the change. The record is an outbound request: it needs `confidence`, a justification that stands on its own, and a `request_status` tracking whether it was filed and what came of it.
    """
    UPSTREAM_PROPOSED = "UPSTREAM_PROPOSED"
    """
    The ontology, or a group curating for it, has proposed the change and it has not landed yet. The record is us tracking somebody else's plan, so it takes a `stance` and no `request_status`. Both obsoletion projects in this repository began in this state.
    """
    UPSTREAM_COMPLETED = "UPSTREAM_COMPLETED"
    """
    The ontology has already made the change. Nothing is owed upstream; what is owed is migrating our own `affected_annotations`, tracked by `adoption_status`. Record `ontology_state_verified` with the date the term's state was actually looked up.
    """


class OntologyChangeStanceEnum(str, Enum):
    """
    This repository's position on a change it did not originate. Absent means nobody has taken one, which is different from agreeing.
    """
    AGREE = "AGREE"
    """
    The change is right and we will migrate to it.
    """
    PARTIALLY_AGREE = "PARTIALLY_AGREE"
    """
    The change is right in substance but some part of it is wrong - a replacement that does not fit, a term that should not be in the batch. Say which part in the justification.
    """
    DISAGREE = "DISAGREE"
    """
    The change should not be made, or not as proposed. Needs the objection argued in the justification; this is the case the schema previously could not express at all.
    """
    NEEDS_CONFIRMATION = "NEEDS_CONFIRMATION"
    """
    We cannot tell yet - the upstream scope is unclear, or whether a term is in the batch has to be confirmed before we touch our own content. A real and common state, and not the same as agreeing.
    """


class OntologyChangeRequestStatusEnum(str, Enum):
    """
    Progress of a request *this repository* made to an ontology. Only applies to a `SELF_PROPOSED` change.
    """
    NOT_FILED = "NOT_FILED"
    """
    Recorded here, not yet raised with the ontology.
    """
    FILED = "FILED"
    """
    Raised on the ontology's tracker; see `upstream_tracker_issue`.
    """
    ACKNOWLEDGED = "ACKNOWLEDGED"
    """
    The ontology's curators have responded without deciding.
    """
    ACCEPTED = "ACCEPTED"
    """
    The ontology made the change. Our own content may still need migrating, which `adoption_status` tracks.
    """
    DECLINED = "DECLINED"
    """
    The ontology considered the request and kept the term as it is.
    """


class OntologyChangeAdoptionStatusEnum(str, Enum):
    """
    How far this repository has got updating its own content for a change that has landed, or will. The counterpart of `request_status`: one tracks what the ontology owes us, this tracks what we owe the ontology's decision.
    """
    NOT_STARTED = "NOT_STARTED"
    """
    Nothing migrated yet. On a landed change this means our reviews still cite the old term.
    """
    IN_PROGRESS = "IN_PROGRESS"
    """
    Some `affected_annotations` migrated, others outstanding.
    """
    COMPLETE = "COMPLETE"
    """
    Every affected record in this repository has been updated.
    """
    NOT_APPLICABLE = "NOT_APPLICABLE"
    """
    The change touches no content here, so there is nothing to migrate. Say so explicitly rather than leaving the slot unset, which reads as not-assessed.
    """


class OntologyChangeTypeEnum(str, Enum):
    """
    Kind of change proposed to an existing ontology term. Each value names a KGCL (Knowledge Graph Change Language) class and carries its URI as `meaning`, so a proposal can be emitted as KGCL and applied with `oaklib apply`. This is a subset of KGCL chosen to cover the changes that actually arise in curation here; add a value when a review needs one rather than forcing a change into OTHER.
    """
    NODE_OBSOLETION_WITH_DIRECT_REPLACEMENT = "NODE_OBSOLETION_WITH_DIRECT_REPLACEMENT"
    """
    Obsolete the term and name the term that replaces it outright (`term replaced by`). Annotations can be repointed mechanically.
    """
    NODE_OBSOLETION_WITH_NO_DIRECT_REPLACEMENT = "NODE_OBSOLETION_WITH_NO_DIRECT_REPLACEMENT"
    """
    Obsolete the term with no single equivalent, optionally offering alternatives (`consider`) in `has_nondirect_replacement`. Each annotation must then be re-curated individually. This is the usual shape when a term conflated two things.
    """
    NODE_DIRECT_MERGE = "NODE_DIRECT_MERGE"
    """
    Merge the term into another, which survives. Use when the two terms denote the same thing, rather than when one is simply preferable.
    """
    NODE_TEXT_DEFINITION_CHANGE = "NODE_TEXT_DEFINITION_CHANGE"
    """
    Change the term's textual definition. `old_value` and `new_value` carry the definitions. Use this where the term is wanted but its definition admits or excludes the wrong things.
    """
    NODE_RENAME = "NODE_RENAME"
    """
    Change the term's label, leaving its meaning alone.
    """
    NEW_SYNONYM = "NEW_SYNONYM"
    """
    Add a synonym, so that literature usage finds the term. `new_value` carries the synonym.
    """
    NODE_MOVE = "NODE_MOVE"
    """
    Move the term under a different parent, where the new parent is neither an ancestor nor a descendant of the old one.
    """
    NODE_DEEPENING = "NODE_DEEPENING"
    """
    Move the term to a more specific parent (down the hierarchy).
    """
    NODE_SHALLOWING = "NODE_SHALLOWING"
    """
    Move the term to a more general parent (up the hierarchy), e.g. when a placement asserts a commitment the evidence does not support.
    """
    EDGE_CREATION = "EDGE_CREATION"
    """
    Add a relation from the term to another, without removing an existing one; `predicate` and `subject` carry the relation and its other end. The usual way to ask for a `part_of` link from a molecular function to the process it serves.
    """
    EDGE_DELETION = "EDGE_DELETION"
    """
    Remove a relation that asserts something unsupported.
    """
    MAPPING_PREDICATE_CHANGE = "MAPPING_PREDICATE_CHANGE"
    """
    Change the predicate of a cross-reference, e.g. an `exactMatch` that should be a `broadMatch`. `old_value` and `new_value` carry the predicates. Note before using this: no slot yet names *which* mapping is being repredicated — `about_node` gives only the GO term, and unlike `REMOVE_MAPPING` there is no field the exported request can point at. Put the mapping's source in `justification` until a slot exists, or the upstream request will name no target.
    """
    REMOVE_MAPPING = "REMOVE_MAPPING"
    """
    Remove a cross-reference or an external-resource mapping that sends annotations to the wrong term, including an InterPro2GO or UniRule mapping onto a term being obsoleted.
    """
    COMPLEX_CHANGE = "COMPLEX_CHANGE"
    """
    A change that KGCL has no single class for, most often a class split - KGCL models merges but not splits, so a split is an obsoletion plus several creations and must be described in the justification. Also for any multi-step change that only makes sense applied together.
    """
    OTHER = "OTHER"
    """
    Any other ontology change; describe it in the justification. Carries no `meaning`, so it cannot be emitted as KGCL.
    """


class SourceDefectTypeEnum(str, Enum):
    """
    Kind of defect in a source database record.
    """
    WRONG_GENE_PRODUCT = "WRONG_GENE_PRODUCT"
    """
    The assertion is attached to the wrong gene or gene product ("that gene, not this gene"), e.g. through a symbol or alias collision. The corrected_value names the gene the evidence is actually about.
    """
    WRONG_REFERENCE = "WRONG_REFERENCE"
    """
    The assertion is keyed to a reference that does not support it (mis-keyed or transposed identifier, or a paper about something else).
    """
    WRONG_TERM = "WRONG_TERM"
    """
    The reference supports a different GO term than the one asserted.
    """
    WRONG_EVIDENCE_CODE = "WRONG_EVIDENCE_CODE"
    """
    The evidence code misrepresents the evidence (e.g. an experimental code on a review or meeting report, IDA for a mutant phenotype).
    """
    MISSING_NEGATION = "MISSING_NEGATION"
    """
    The reference reports the opposite, so the row should carry NOT.
    """
    WRONG_WITH_FROM = "WRONG_WITH_FROM"
    """
    The WITH/FROM (interactor, donor or source) identifier is wrong.
    """
    WRONG_QUALIFIER = "WRONG_QUALIFIER"
    """
    The relation/qualifier is wrong (e.g. enables vs involved_in).
    """
    WRONG_CAUSAL_RELATION = "WRONG_CAUSAL_RELATION"
    """
    A GO-CAM causal edge has the wrong relation or direction.
    """
    WRONG_STATEMENT = "WRONG_STATEMENT"
    """
    A curated free-text statement in the source (a MOD gene description, a UniProt FUNCTION or other comment) is contradicted by the literature. Recorded on the reference_review of the reference that cites the source text; slot names the field (e.g. CC:FUNCTION, MOD_provided_gene_description), record the source record, and asserted_value the offending sentence copied verbatim from the cited text. requested_change is CHECK: the explanation says what the text should say, and the resource rewrites it.
    """
    OUTDATED_STATEMENT = "OUTDATED_STATEMENT"
    """
    A curated free-text statement was true to the knowledge of its time but has been superseded (e.g. "novel protein", "no obvious function in RNAi assays" for a gene with established mutant phenotypes). Recorded like WRONG_STATEMENT: asserted_value is the superseded sentence verbatim, requested_change is CHECK.
    """
    MISSING_STATEMENT = "MISSING_STATEMENT"
    """
    A curated description or annotation set omits or has lost content that the source itself previously carried or that is central to the gene (e.g. an automated description that dropped its function sentences between releases). Nothing wrong is asserted, so, as for MISSING_ISOFORM, asserted_value names the record that lacks the content (same as record) and requested_change is ADD; the explanation states the content to add.
    """
    MISSING_ISOFORM = "MISSING_ISOFORM"
    """
    An isoform established in the literature is not among the isoforms of the reviewed UniProt entry. asserted_value is the entry (UniProtKB:Q96PV0); corrected_value names a sequence that carries the isoform (RefSeq:NP_001123538.1 or an unreviewed accession).
    """
    DUPLICATE_ASSERTION = "DUPLICATE_ASSERTION"
    """
    One assertion is present more than once in a source's annotation set: the same gene product, term, reference and evidence code entered repeatedly, differing only in incidentals such as date or qualifier. Distinct from ReferenceReplacementReasonEnum's DUPLICATE_RECORD, which is about two reference records for one paper. asserted_value names the duplicated rows (dates or qualifiers that distinguish them) and requested_change is DELETE_ROW for the copies to retire; the explanation says which row to keep and why.
    """
    OTHER = "OTHER"
    """
    Any other source-record defect; describe it in the explanation.
    """


class SourceResourceEnum(str, Enum):
    """
    Resource responsible for fixing a source defect. For GOA rows this is the assigned_by group.
    """
    TAIR = "TAIR"
    UNIPROT = "UNIPROT"
    GOA_EBI = "GOA_EBI"
    """
    EBI GOA curation (assigned_by GOA / UniProt-GOA).
    """
    GO_CAM = "GO_CAM"
    """
    A GO-CAM model (fixed in Noctua by the model's contributors).
    """
    GO_CENTRAL = "GO_CENTRAL"
    """
    GO Central / PAINT phylogenetic annotation.
    """
    INTACT = "INTACT"
    MGI = "MGI"
    RGD = "RGD"
    ZFIN = "ZFIN"
    FLYBASE = "FLYBASE"
    WORMBASE = "WORMBASE"
    SGD = "SGD"
    POMBASE = "POMBASE"
    DICTYBASE = "DICTYBASE"
    XENBASE = "XENBASE"
    ALLIANCE = "ALLIANCE"
    """
    Alliance of Genome Resources (e.g. its automated gene descriptions).
    """
    ECOCYC = "ECOCYC"
    REACTOME = "REACTOME"
    ARUK_UCL = "ARUK_UCL"
    """
    ARUK-UCL / BHF-UCL curation groups.
    """
    CACAO = "CACAO"
    """
    CACAO community curation (student annotation challenge).
    """
    ECOLIWIKI = "ECOLIWIKI"
    """
    EcoliWiki community curation of E. coli genes.
    """
    COLLECTF = "COLLECTF"
    """
    CollecTF curation of bacterial transcription factor binding sites.
    """
    PSEUDOCAP = "PSEUDOCAP"
    """
    Pseudomonas Community Annotation Project.
    """
    MTBBASE = "MTBBASE"
    """
    MTBBASE curation of Mycobacterium tuberculosis genes.
    """
    PINC = "PINC"
    """
    PINC curation group (assigned_by PINC in GOA).
    """
    INTERPRO = "INTERPRO"
    """
    InterPro, including the InterPro2GO mappings behind GO_REF:0000002 and the signature descriptions those mappings are drawn from. The fix is to the entry's GO mapping or its description, not to any gene's annotation.
    """
    PANTHER = "PANTHER"
    """
    A PANTHER family or ancestral-node GO association, as propagated by UniProt's TreeGrafter (GO_REF:0000118). Distinct from GO_CENTRAL, which is PAINT's own IBD/IBA curation: a term can be wrong on a PANTHER node without PAINT asserting it, and the two are fixed in different places.
    """
    COMPLEX_PORTAL = "COMPLEX_PORTAL"
    """
    Complex Portal curation of macromolecular complexes.
    """
    ENSEMBL = "ENSEMBL"
    """
    An Ensembl gene build or its gene model, including models propagated into UniProt TrEMBL.
    """
    NCBI = "NCBI"
    """
    NCBI Gene or RefSeq records and their gene models.
    """
    ENZYME = "ENZYME"
    """
    The ExPASy ENZYME / EC nomenclature record, e.g. a transferred or deleted EC class still cited as live.
    """
    DISPROT = "DISPROT"
    """
    DisProt curation of intrinsically disordered regions.
    """
    HPA = "HPA"
    """
    Human Protein Atlas, including its antibody-based localisations.
    """
    CAFA = "CAFA"
    """
    A CAFA challenge annotation set.
    """
    GOC = "GOC"
    """
    The GO Consortium's ontology editors, for a defect in a term itself - its label, definition, or placement in the graph - rather than in any annotation using it.
    """
    SYNGO = "SYNGO"
    """
    SynGO expert curation of synaptic genes (assigned_by SynGO in GOA). SynGO annotates the species studied and maps the annotation to the human ortholog, so a defect can sit on the rodent row, the human row, or both.
    """
    AGBASE = "AGBASE"
    """
    AgBase curation (assigned_by AgBase in GOA).
    """
    HGNC_UCL = "HGNC_UCL"
    """
    The HGNC-UCL curation group (assigned_by HGNC-UCL in GOA). A separate group from ARUK_UCL: both are at UCL, but a report has to reach the team that made the row.
    """
    PARKINSONSUK_UCL = "PARKINSONSUK_UCL"
    """
    The ParkinsonsUK-UCL curation group (assigned_by ParkinsonsUK-UCL in GOA). As for HGNC_UCL, distinct from ARUK_UCL despite the shared institution.
    """
    GDB = "GDB"
    """
    The legacy GDB annotation set (assigned_by GDB in GOA), largely TAS rows on human entries.
    """
    YUBIOLAB = "YUBIOLAB"
    """
    YuBioLab curation (assigned_by YuBioLab in GOA).
    """
    MENGO = "MENGO"
    """
    MENGO, the microbial energy processes GO curation project (assigned_by MENGO in GOA).
    """
    PROSITE = "PROSITE"
    """
    A PROSITE pattern or its ProRule (e.g. PS00161 / PRU10119), where the rule places a protein name, EC number or feature on every match of a motif too broad to support it. The fix is to the rule's scope. Distinct from UNIPROT, which only applies the rule, and from INTERPRO, whose InterPro2GO mappings are a different mechanism; PROSITE assigns no GOA rows of its own.
    """
    RCSB_PDB = "RCSB_PDB"
    """
    RCSB PDB entry or entity metadata - a deposition's description strings rather than its sequences or coordinates.
    """
    AFFINAGE = "AFFINAGE"
    """
    An Affinage gene record (the Cheeseman Lab LLM synthesis served at affinage.wi.mit.edu and cached here as GENE-deep-research-affinage.md). The defect is in the synthesis itself - a wrong grounding, an omitted complex, a malformed citation - not in any GOA row, so `record` is the record's URL and `slot` is the field within it.
    """
    OTHER = "OTHER"
    """
    Name the resource in the explanation.
    """


class SourceDefectCauseEnum(str, Enum):
    """
    Likely mechanism by which a source defect arose.
    """
    SYMBOL_COLLISION = "SYMBOL_COLLISION"
    """
    Two genes share a symbol or alias and the wrong one was picked.
    """
    LEGACY_ALIAS = "LEGACY_ALIAS"
    """
    An outdated gene name in the paper was mapped to the wrong current locus.
    """
    IDENTIFIER_TRANSPOSITION = "IDENTIFIER_TRANSPOSITION"
    """
    Digit transposition or typo in an identifier.
    """
    SEQUENCE_MISMAPPING = "SEQUENCE_MISMAPPING"
    """
    Primers, probes or constructs in the paper map to a different locus.
    """
    CONTAMINANT = "CONTAMINANT"
    """
    A common affinity-purification contaminant recorded as a real partner.
    """
    OVER_PROPAGATION = "OVER_PROPAGATION"
    """
    An annotation was propagated beyond the clade, family or node where its evidence holds - a single seed spread across a heterogeneous family, or a node association emitted to every descendant. The fix is at the seed or the node, not on the rows that inherit it.
    """
    SCOPE_OVER_REACH = "SCOPE_OVER_REACH"
    """
    A mapping or rule correct for some members of a signature or family was applied to members outside that scope, most often across a taxon boundary (e.g. an own-process term applied to the viral members of a family whose bacterial members it fits).
    """
    LABEL_WITHOUT_DEFINITION = "LABEL_WITHOUT_DEFINITION"
    """
    A term was chosen from its label while its definition says something else, including near-miss labels that sit in unrelated parts of the graph (nucleoside vs nucleotide binding; "dark reaction" read as "light-independent").
    """
    SPECULATION_AS_ASSERTION = "SPECULATION_AS_ASSERTION"
    """
    A hedged statement in the source - "may function as", "probable", a family description's surviving speculation - was promoted into an asserted annotation.
    """
    PRACTICE_CHANGE = "PRACTICE_CHANGE"
    """
    A curation programme's convention changed, so a dated cohort of rows shares a defect that is not a per-row judgement (e.g. a qualifier used consistently across one campaign's output). Fixable in bulk, and the explanation should give the date range and row count.
    """
    ORTHOLOG_TRANSFER_AS_EXPERIMENTAL = "ORTHOLOG_TRANSFER_AS_EXPERIMENTAL"
    """
    An annotation made from an experiment in another species was recorded on the gene with an experimental evidence code (IDA, IMP, ...) rather than as an orthology transfer (ISO). The experiment can be sound; the row misstates how its evidence reaches this gene. Usually a resource's documented convention, so raise it once rather than per row.
    """
    CONTEXT_NOT_ASSAYED = "CONTEXT_NOT_ASSAYED"
    """
    The cited work shows the activity but not the biological context the term asserts. Typical case: a precomposed "X involved in Y" term (for example a channel activity involved in regulation of presynaptic membrane potential) annotated from a protein expressed in heterologous cells, which can support X but cannot reach Y. The correction is usually the plain activity term.
    """
    BACKGROUND_CLAIM_CURATED = "BACKGROUND_CLAIM_CURATED"
    """
    The annotation rests on a statement the cited paper makes about earlier work (typically in its abstract or introduction, with a citation), not on any result the paper itself reports. The paper can be sound; it contains no experiment on this gene for this term. Pair with defect_type WRONG_REFERENCE; corrected_value is the primary paper the statement cites, when it can be identified.
    """
    OVERINTERPRETED_RESULT = "OVERINTERPRETED_RESULT"
    """
    The paper does report an experiment on this gene, but the annotation claims more than the result shows, e.g. a NOT drawn from a weak single-knockdown phenotype that a redundant paralog or homeolog masks, or a process term drawn from a marker change alone. Distinct from SPECULATION_AS_ASSERTION, where the source itself hedges.
    """
    OTHER = "OTHER"
    UNKNOWN = "UNKNOWN"


class SourceDefectConfidenceEnum(str, Enum):
    """
    How firmly a source defect is established.
    """
    CONFIRMED = "CONFIRMED"
    """
    Verified against primary data (full text, sequence, live resource query); the report can be filed as a correction.
    """
    PROBABLE = "PROBABLE"
    """
    Strong but incomplete evidence (e.g. abstract only); the report should be filed as a query to the curators.
    """
    SUSPECTED = "SUSPECTED"
    """
    Plausible concern worth raising, not yet verified.
    """


class SourceDefectRequestedChangeEnum(str, Enum):
    """
    The change a source defect asks the responsible resource to make.
    """
    REPOINT = "REPOINT"
    """
    Replace asserted_value with corrected_value in the same slot.
    """
    DELETE_VALUE = "DELETE_VALUE"
    """
    Remove asserted_value from the slot and keep the rest of the record (e.g. drop one has_input from a GO-CAM activity).
    """
    DELETE_ROW = "DELETE_ROW"
    """
    Delete the whole record (e.g. a GAF row whose only support is a mis-keyed reference).
    """
    ADD = "ADD"
    """
    Add something the record lacks, e.g. a missing isoform; corrected_value names what should be added.
    """
    CHECK = "CHECK"
    """
    The value is wrong or doubtful, but the right change depends on information the reviewer could not see (e.g. a full text). The explanation gives the alternatives.
    """


class SourceDefectReportStatusEnum(str, Enum):
    """
    Progress of an upstream report.
    """
    NOT_REPORTED = "NOT_REPORTED"
    REPORTED = "REPORTED"
    ACKNOWLEDGED = "ACKNOWLEDGED"
    FIXED = "FIXED"
    """
    The source has corrected the record (re-fetch to confirm).
    """
    DECLINED = "DECLINED"
    """
    The resource reviewed the report and kept the record.
    """


class ExecutableModelTypeEnum(str, Enum):
    """
    The modelling formalism of an executable model.
    """
    BOOLEAN = "BOOLEAN"
    """
    Logical (Boolean or multi-valued) network.
    """
    KINETIC = "KINETIC"
    """
    Kinetic model of reaction rates (ODE or stochastic).
    """
    CONSTRAINT_BASED = "CONSTRAINT_BASED"
    """
    Constraint-based / flux-balance model, including genome-scale metabolic models.
    """
    AGENT_BASED = "AGENT_BASED"
    """
    Agent-based model of cells or molecules.
    """
    OTHER = "OTHER"
    """
    Any other executable formalism.
    """


class ModelDerivationEnum(str, Enum):
    """
    Where an executable model comes from.
    """
    DERIVED_FROM_MODULE = "DERIVED_FROM_MODULE"
    """
    Generated deterministically from the module document; never edited by hand.
    """
    EXTERNAL = "EXTERNAL"
    """
    A published or third-party model associated with the module through a reviewed mapping.
    """


class AttractorKindEnum(str, Enum):
    """
    Long-term behaviour of a dynamical model under a scenario.
    """
    FIXED_POINT = "FIXED_POINT"
    """
    A stable steady state in which no element changes.
    """
    CYCLIC = "CYCLIC"
    """
    A complex attractor in which some elements keep changing. In a Boolean model under negative feedback this reads as "no sustained steady state" (a pulse, adaptation or oscillation), not as a claim that cells oscillate.
    """


class ModuleScopeEnum(str, Enum):
    """
    How concrete the module document is expected to be.
    """
    CONCRETE = "CONCRETE"
    """
    A module representing a specific pathway, complex, process, or taxon-scoped realization where terminal steps should generally ground to representative members.
    """
    ABSTRACT = "ABSTRACT"
    """
    A reusable motif or template that intentionally uses abstract participant selectors and is not expected to ground each terminal node to concrete representative proteins.
    """


class ModuleTypeEnum(str, Enum):
    """
    Broad type of biological module node.
    """
    MODULE = "MODULE"
    """
    Generic or unspecified module.
    """
    BIOLOGICAL_PROCESS = "BIOLOGICAL_PROCESS"
    """
    Biological-process-like module.
    """
    MOLECULAR_FUNCTION = "MOLECULAR_FUNCTION"
    """
    Molecular-function-like module.
    """
    METABOLIC_PATHWAY = "METABOLIC_PATHWAY"
    """
    Metabolic pathway or pathway segment.
    """
    SIGNALING_PATHWAY = "SIGNALING_PATHWAY"
    """
    Signaling pathway or pathway segment.
    """
    DEVELOPMENTAL_PROCESS = "DEVELOPMENTAL_PROCESS"
    """
    Developmental process, stage, or program.
    """
    CELLULAR_COMPONENT = "CELLULAR_COMPONENT"
    """
    Cellular component or structure viewed as a module.
    """
    ORGANELLE_LIFECYCLE = "ORGANELLE_LIFECYCLE"
    """
    Assembly, maintenance, operation, and turnover of an organelle.
    """
    PROTEIN_COMPLEX = "PROTEIN_COMPLEX"
    """
    Protein complex or complex lifecycle.
    """
    REACTION = "REACTION"
    """
    Reaction-like module step.
    """
    TRANSPORT_STEP = "TRANSPORT_STEP"
    """
    Transport or translocation step.
    """
    REGULATORY_STEP = "REGULATORY_STEP"
    """
    Regulatory or control step.
    """


class VariantKindEnum(str, Enum):
    """
    The layer of a module rule that a variant set's alternatives belong to. A process step requires a molecular function (close to binary); that function is carried out by one of several families, domains or complexes (open-world). See projects/ORGANELLE_LIFECYCLES/two-layer-model.md.
    """
    REALIZER = "REALIZER"
    """
    The variants are alternative carriers of the same required activity: families, domains, complexes, isozymes, paralogs or lineage-specific proteins. A gap means the activity is expected but no known carrier was found, which may reflect a divergent homolog, an unknown family or an assembly gap as much as a real loss.
    """
    ROUTE = "ROUTE"
    """
    The variants are alternative ways of achieving the step: different activities or step sequences, such as SCOT-dependent versus ligase-dependent acetoacetate activation. A gap means none of the modelled routes is present.
    """


class VariantSelectionEnum(str, Enum):
    """
    How variants in a variant set may be selected in a realization.
    """
    EXACTLY_ONE = "EXACTLY_ONE"
    """
    Exactly one variant applies.
    """
    ONE_OR_MORE = "ONE_OR_MORE"
    """
    One or more variants may apply.
    """
    ZERO_OR_MORE = "ZERO_OR_MORE"
    """
    Variants are optional and any number may apply.
    """


class ChainingStatusEnum(str, Enum):
    """
    Curator adjudication of reaction continuity across a module connection (whether the upstream reaction's product is consumed as the downstream reaction's substrate). Used as an explicit override for the advisory, non-blocking automated chaining check.
    """
    VERIFIED = "VERIFIED"
    """
    The upstream product is confirmed to be the downstream substrate (curator-confirmed continuity).
    """
    KNOWLEDGE_GAP = "KNOWLEDGE_GAP"
    """
    The connecting intermediate or enzyme is genuinely not known; the break reflects missing biological knowledge, not a modelling error.
    """
    MAPPING_GAP = "MAPPING_GAP"
    """
    The chemistry is known but the GO/RHEA (or GO/ChEBI) mapping does not yet capture the link, so the automated check cannot see the continuity.
    """
    NOT_APPLICABLE = "NOT_APPLICABLE"
    """
    Chaining does not apply to this connection (e.g. a regulatory or non-metabolic edge, or a spiral re-entry handled elsewhere).
    """
    UNVERIFIED = "UNVERIFIED"
    """
    Continuity has not been assessed (explicitly, as opposed to simply leaving the field unset).
    """


class ConformanceStatusEnum(str, Enum):
    """
    How closely a module node matches a template motif it conforms to.
    """
    EXACT = "EXACT"
    """
    The node matches the template motif exactly: same steps, function terms, and connection topology, with no recorded deviations.
    """
    WITH_DEVIATIONS = "WITH_DEVIATIONS"
    """
    The node matches the template motif apart from the differences listed in deviations (e.g. a merged or missing tier, a substituted term).
    """
    EXTENDS = "EXTENDS"
    """
    The node contains the full template motif and adds further steps or structure beyond it.
    """


class ParticipantSelectorTypeEnum(str, Enum):
    """
    How a module annoton participant is selected.
    """
    GENE = "GENE"
    """
    A concrete gene.
    """
    GENE_PRODUCT = "GENE_PRODUCT"
    """
    A concrete gene product, protein, isoform, or form.
    """
    PROTEIN_COMPLEX = "PROTEIN_COMPLEX"
    """
    A concrete protein-containing complex or subcomplex.
    """
    FAMILY = "FAMILY"
    """
    Any member of a specified family or orthogroup.
    """
    DOMAIN = "DOMAIN"
    """
    Any entity with a specified domain, motif, or site.
    """
    ORTHOLOG_OF = "ORTHOLOG_OF"
    """
    Any ortholog of a specified gene.
    """
    HOMOLOG_OF = "HOMOLOG_OF"
    """
    Any homolog of a specified gene.
    """
    ANY_WITH_FUNCTION = "ANY_WITH_FUNCTION"
    """
    Any participant satisfying the specified molecular function descriptor.
    """
    ANY_WITH_DOMAIN = "ANY_WITH_DOMAIN"
    """
    Any participant satisfying the specified domain descriptor.
    """
    ANY_PARTICIPANT = "ANY_PARTICIPANT"
    """
    An unspecified participant.
    """


class ModuleConnectionTypeEnum(str, Enum):
    """
    Common connection types between module elements.
    """
    PRECEDES = "PRECEDES"
    """
    The source occurs before the target.
    """
    CAUSES = "CAUSES"
    """
    The source causally promotes or produces the target.
    """
    POSITIVELY_REGULATES = "POSITIVELY_REGULATES"
    """
    The source positively regulates the target.
    """
    NEGATIVELY_REGULATES = "NEGATIVELY_REGULATES"
    """
    The source negatively regulates the target.
    """
    PROVIDES_INPUT_FOR = "PROVIDES_INPUT_FOR"
    """
    The source provides material, signal, or context used by the target.
    """
    HAS_INPUT = "HAS_INPUT"
    """
    The target has the source as input.
    """
    HAS_OUTPUT = "HAS_OUTPUT"
    """
    The source has the target as output.
    """
    PART_OF = "PART_OF"
    """
    The source is part of the target.
    """


class EvidenceType(str, Enum):
    """
    Gene Ontology evidence codes mapped to Evidence and Conclusion Ontology (ECO) terms,
plus explicitly supported ECO identifiers when a source row omits its GO shorthand. Literal ECO
identifiers preserve the source evidence; they are not inferred GO code mappings.
    """
    EXP = "EXP"
    """
    Inferred from Experiment
    """
    IDA = "IDA"
    """
    Inferred from Direct Assay
    """
    IPI = "IPI"
    """
    Inferred from Physical Interaction
    """
    IMP = "IMP"
    """
    Inferred from Mutant Phenotype
    """
    IGI = "IGI"
    """
    Inferred from Genetic Interaction
    """
    IEP = "IEP"
    """
    Inferred from Expression Pattern
    """
    HTP = "HTP"
    """
    Inferred from High Throughput Experiment
    """
    HDA = "HDA"
    """
    Inferred from High Throughput Direct Assay
    """
    HMP = "HMP"
    """
    Inferred from High Throughput Mutant Phenotype
    """
    HGI = "HGI"
    """
    Inferred from High Throughput Genetic Interaction
    """
    HEP = "HEP"
    """
    Inferred from High Throughput Expression Pattern
    """
    IBA = "IBA"
    """
    Inferred from Biological aspect of Ancestor
    """
    IBD = "IBD"
    """
    Inferred from Biological aspect of Descendant
    """
    IKR = "IKR"
    """
    Inferred from Key Residues
    """
    IRD = "IRD"
    """
    Inferred from Rapid Divergence
    """
    ISS = "ISS"
    """
    Inferred from Sequence or structural Similarity
    """
    ISO = "ISO"
    """
    Inferred from Sequence Orthology
    """
    ISA = "ISA"
    """
    Inferred from Sequence Alignment
    """
    ISM = "ISM"
    """
    Inferred from Sequence Model
    """
    IGC = "IGC"
    """
    Inferred from Genomic Context
    """
    RCA = "RCA"
    """
    Inferred from Reviewed Computational Analysis
    """
    TAS = "TAS"
    """
    Traceable Author Statement
    """
    NAS = "NAS"
    """
    Non-traceable Author Statement
    """
    IC = "IC"
    """
    Inferred by Curator
    """
    ND = "ND"
    """
    No biological Data available
    """
    IEA = "IEA"
    """
    Inferred from Electronic Annotation
    """
    ECOCOLON0007744 = "ECO:0007744"
    """
    combinatorial computational and experimental evidence used in manual assertion
    """
    ECOCOLON0000312 = "ECO:0000312"
    """
    imported information used in manual assertion. Like ECO:0007744, this has no GAF letter code, so QuickGO serves such a row with a null goEvidence and a resource submitting GPAD can place it in a GOA file with the evidence-code column empty. See docs/goa-evidence.md.
    """


class PaintLossEvidenceEnum(str, Enum):
    """
    PAINT evidence codes that record a loss of function on a tree node.
    """
    IRD = "IRD"
    """
    Inferred from Rapid Divergence; blocks the ancestral IBD, emits no leaf annotation.
    """
    IKR = "IKR"
    """
    Inferred from Key Residues; propagates to leaves as NOT|IBA.
    """


class PaintLossAgreementEnum(str, Enum):
    """
    How a gene review's evidence relates to a PAINT loss on its lineage.
    """
    AGREES = "AGREES"
    """
    The review's evidence supports the loss for this gene.
    """
    CONTRADICTED = "CONTRADICTED"
    """
    The review has direct evidence that this gene keeps the function.
    """
    TOO_BROAD = "TOO_BROAD"
    """
    The loss is right for part of the clade but not for this gene's branch, as judged by the family review.
    """
    UNRESOLVED = "UNRESOLVED"
    """
    The review neither confirms nor refutes the loss for this gene.
    """


class PropagationRootCauseEnum(str, Enum):
    """
    Mechanical root-cause classification for propagated or inferred annotations. This distinguishes bad source annotations from bad propagation decisions and term-scoping issues.
    """
    NO_FAILURE_CORE = "NO_FAILURE_CORE"
    """
    The propagated annotation is correct and core for the target.
    """
    NO_FAILURE_NON_CORE = "NO_FAILURE_NON_CORE"
    """
    The propagated annotation is biologically defensible but contextual, secondary, or generic.
    """
    SOURCE_BAD = "SOURCE_BAD"
    """
    The source annotation is wrong, miscited, homonym-confused, or contradicted.
    """
    SOURCE_STALE_OR_MISSING = "SOURCE_STALE_OR_MISSING"
    """
    The transferred term no longer appears on the current source record, or donor tracing cannot recover it.
    """
    SOURCE_WEAK_OR_INFERRED = "SOURCE_WEAK_OR_INFERRED"
    """
    The source exists but is only inferred, statement-level, or otherwise weak for propagation.
    """
    EVIDENCE_CIRCULAR_OR_REDUNDANT = "EVIDENCE_CIRCULAR_OR_REDUNDANT"
    """
    The propagation chain transfers from another transfer, or the target already has stronger direct evidence.
    """
    PROPAGATION_BAD = "PROPAGATION_BAD"
    """
    The source annotation is sound, but the term should not propagate to this target.
    """
    TERM_SCOPING_PROBLEM = "TERM_SCOPING_PROBLEM"
    """
    The biology is related, but the GO term is too broad, too specific, or has the wrong role or qualifier.
    """
    UNRESOLVED = "UNRESOLVED"
    """
    The propagation issue was investigated but could not be classified confidently.
    """


class PropagationFailureModeEnum(str, Enum):
    """
    Biological subtype for a propagation or inference issue.
    """
    WRONG_ORTHOLOG_OR_PARALOG = "WRONG_ORTHOLOG_OR_PARALOG"
    """
    Donor/source is a paralog, expanded family member, or wrong subfamily.
    """
    FUNCTIONAL_DIVERGENCE = "FUNCTIONAL_DIVERGENCE"
    """
    Target retained fold or orthology but changed substrate, product, activity, or pathway role.
    """
    PSEUDO_OR_SUBACTIVITY_LOSS = "PSEUDO_OR_SUBACTIVITY_LOSS"
    """
    Catalytic residues or a specific sub-activity are lost even though the domain remains.
    """
    CONTEXT_OR_TISSUE_MISMATCH = "CONTEXT_OR_TISSUE_MISMATCH"
    """
    Donor evidence is tissue, developmental, organismal, or disease-context specific.
    """
    LINEAGE_OR_TAXON_MISMATCH = "LINEAGE_OR_TAXON_MISMATCH"
    """
    Process does not occur in the target lineage or organelle system.
    """
    COMPARTMENT_OR_COMPLEX_MISMATCH = "COMPARTMENT_OR_COMPLEX_MISMATCH"
    """
    Localization, complex membership, or pathway compartment does not transfer.
    """
    REGULATORY_SIGN_INVERSION = "REGULATORY_SIGN_INVERSION"
    """
    Family contains activators and inhibitors, and a positive/negative regulatory term leaks across members.
    """
    ROLE_CONFLATION = "ROLE_CONFLATION"
    """
    Substrate, regulator, effector, or specificity subunit is annotated as the agent or core machinery.
    """
    GRANULARITY_MISMATCH = "GRANULARITY_MISMATCH"
    """
    Parent term is true but uninformative, or child term overstates specificity.
    """
    SOURCE_MISCITATION = "SOURCE_MISCITATION"
    """
    Source evidence points to the wrong gene, organism, publication, or homonym.
    """
    SOURCE_EVIDENCE_WEAK = "SOURCE_EVIDENCE_WEAK"
    """
    Source evidence is inferred, statement-level, stale, or otherwise too weak for confident propagation.
    """
    CIRCULAR_PROPAGATION = "CIRCULAR_PROPAGATION"
    """
    Propagation chain depends on another propagated annotation rather than independent source evidence.
    """


class ResidueClaimEnum(str, Enum):
    """
    What a residue claim asserts about the target protein.
    """
    LOST = "LOST"
    """
    The target does not carry the anchor's functional residue -- it is substituted, or no residue aligns to that position at all.
    """
    RETAINED = "RETAINED"
    """
    The target does carry the residue. Worth recording explicitly: a retained site refutes a "lacks the catalytic residue" argument, which is how the CASP12 and LPA errors would have been caught.
    """
    SUBSTITUTED = "SUBSTITUTED"
    """
    The residue differs but the substitution is conservative or otherwise argued not to abolish function. Distinct from LOST, which asserts the function is gone.
    """


class ResidueClaimMethodEnum(str, Enum):
    """
    How the anchor-to-target position correspondence was established.
    """
    MSA = "MSA"
    """
    Multiple sequence alignment; record the alignment_release.
    """
    STRUCTURE = "STRUCTURE"
    """
    Structural superposition or a solved complex.
    """
    UNIPROT_FEATURE = "UNIPROT_FEATURE"
    """
    Both positions read from UniProt feature tables on their own records, with no alignment step.
    """
    LITERATURE = "LITERATURE"
    """
    A publication states the correspondence directly; cite it in review.supported_by.
    """


class PropagationSourceStatusEnum(str, Enum):
    """
    Mechanical status of a source entity with respect to a propagated target annotation.
    """
    SUPPORTS_TRANSFER = "SUPPORTS_TRANSFER"
    """
    Source evidence supports the term and the transfer to the target.
    """
    SUPPORTS_SOURCE_BUT_NOT_TARGET = "SUPPORTS_SOURCE_BUT_NOT_TARGET"
    """
    Source evidence supports the source annotation, but propagation to the target is unsafe.
    """
    SOURCE_BAD = "SOURCE_BAD"
    """
    Source annotation or source citation is itself wrong.
    """
    SOURCE_STALE_OR_MISSING = "SOURCE_STALE_OR_MISSING"
    """
    Current source record no longer carries the transferred term, or tracing cannot recover it.
    """
    SOURCE_WEAK_OR_INFERRED = "SOURCE_WEAK_OR_INFERRED"
    """
    Source exists but is only inferred, statement-level, or otherwise weak.
    """
    CIRCULAR_OR_REDUNDANT = "CIRCULAR_OR_REDUNDANT"
    """
    Source participates in a circular transfer chain or adds no independent support.
    """
    NOT_RELEVANT = "NOT_RELEVANT"
    """
    Source was inspected but is not relevant to the target annotation.
    """
    UNRESOLVED = "UNRESOLVED"
    """
    Source could not be classified confidently.
    """


class ActionEnum(str, Enum):
    ACCEPT = "ACCEPT"
    """
    Accept the existing annotation as-is, no modifications, and retain as representing the core function of the gene. For an ND (No biological Data available) root-term row, ACCEPT means the annotation follows the evidence-code guideline (no literature on this gene product, in this species, identifies a function in that aspect); it does not make the root term a core function.
    """
    KEEP_AS_NON_CORE = "KEEP_AS_NON_CORE"
    """
    Keep the existing annotation as-is, but mark it as non-core. For pleiotropic genes, this may be the developmental processes, or other processes that are not the core function of the gene.
    """
    REMOVE = "REMOVE"
    """
    Remove the existing annotation, as it is unlikely to be correct based on combined evidence
    """
    MODIFY = "MODIFY"
    """
    The essence of the annotation is sound, but there are better terms to use (use in combination with proposed_replacement_terms). if the term is too general, then MODIFY should be used, with a proposed replacement term for the correct specific function. sometimes terms can also be overly specific and contorted, so in some cases you might want to generalize
    """
    MARK_AS_OVER_ANNOTATED = "MARK_AS_OVER_ANNOTATED"
    """
    The term is not entirely wrong, but likely represents an over-annotation of the gene
    """
    TOO_GENERAL = "TOO_GENERAL"
    """
    The term is true of the gene, but so broad that it adds nothing, because a more specific term asserted elsewhere in this review (ACCEPT, KEEP_AS_NON_CORE, NEW, or a MODIFY replacement) already entails it. This is a judgment about the term's informativeness, not about this row's evidence, which is weighed separately; it never means the claim is false. Use REMOVE only for claims that are unlikely to be correct, and MODIFY when this row's own evidence supports a more specific term. Use sparingly: a broader term that still says something useful about the gene (e.g. a pathway-level process alongside a specific step) should be accepted or kept as non-core.
    """
    UNDECIDED = "UNDECIDED"
    """
    The annotation is not clear, and the reviewer is not sure what to do with it. ALWAYS USE THIS IF YOU ARE UNABLE TO ACCESS RELEVANT PUBLICATIONS
    """
    PENDING = "PENDING"
    """
    The review entry is a stub, and the review has not been completed yet.
    """
    NEW = "NEW"
    """
    This is a proposed annotation, not one that exists in the existing GO annotations. Use this to propose a new annotation not covered by the existing GO annotations. Use this conservatively, do not over-annotate, especially for biological process. Do not use for indirect or pleiotropic effects. Be sure you have good evidence, this can be from multiple sources.
    """


class AnnotationQualifierEnum(str, Enum):
    """
    GO annotation qualifiers specifying the relationship between a gene product and a GO term. These correspond to the QUALIFIER column in GAF/GPAD files and the QuickGO API.
    """
    enables = "enables"
    """
    The gene product has the molecular function activity (MF qualifier). The gene product independently possesses this catalytic or binding activity.
    """
    contributes_to = "contributes_to"
    """
    The gene product contributes to a molecular function as part of a complex (MF qualifier). The gene product does not independently have this activity but is required for the complex to have it. Typical for accessory/structural subunits of multi-protein complexes (e.g., accessory subunit of NADH dehydrogenase).
    """
    involved_in = "involved_in"
    """
    The gene product is involved in a biological process (BP qualifier).
    """
    acts_upstream_of = "acts_upstream_of"
    """
    The gene product acts upstream of or within a biological process (BP qualifier).
    """
    acts_upstream_of_positive_effect = "acts_upstream_of_positive_effect"
    """
    Acts upstream of or within, positive effect (BP qualifier).
    """
    acts_upstream_of_negative_effect = "acts_upstream_of_negative_effect"
    """
    Acts upstream of or within, negative effect (BP qualifier).
    """
    acts_upstream_of_or_within = "acts_upstream_of_or_within"
    """
    Acts upstream of or within a biological process (BP qualifier).
    """
    acts_upstream_of_or_within_positive_effect = "acts_upstream_of_or_within_positive_effect"
    """
    Acts upstream of or within, positive effect (BP qualifier).
    """
    acts_upstream_of_or_within_negative_effect = "acts_upstream_of_or_within_negative_effect"
    """
    Acts upstream of or within, negative effect (BP qualifier).
    """
    located_in = "located_in"
    """
    The gene product is located in a cellular component (CC qualifier).
    """
    is_active_in = "is_active_in"
    """
    The gene product is active in a cellular component (CC qualifier). Stronger than located_in -- implies the gene product carries out its molecular function in this location.
    """
    part_of = "part_of"
    """
    The gene product is part of a cellular component, typically a complex (CC qualifier).
    """
    colocalizes_with = "colocalizes_with"
    """
    The gene product colocalizes with a cellular component (CC qualifier). Weaker than located_in or part_of.
    """


class GOTermEnum(str):
    """
    A term in the GO ontology (including roots, to allow ND annotations)
    """
    pass


class NCBITaxonEnum(str):
    """
    Any taxon in the NCBI Taxonomy. Checked lazily (progressive caching), so the full taxonomy is never expanded.
    """
    pass


class GOMolecularActivityEnum(str):
    """
    A molecular activity term in the GO ontology
    """
    pass


class GOBiologicalProcessEnum(str):
    """
    A biological process term in the GO ontology
    """
    pass


class GOCellularLocationEnum(str):
    """
    A cellular location term in the GO ontology: a descendant of GO:0110165 cellular anatomical entity or of GO:0044423 virion component, the two branches GORULE:0000061 allows with located_in / is_active_in / colocalizes_with. Excludes protein-containing complexes (GO:0032991), which take part_of.
    """
    pass


class GOProteinContainingComplexEnum(str):
    """
    A protein-containing complex term in the GO ontology
    """
    pass


class ROTermEnum(str):
    """
    A term in the relation ontology
    """
    pass


class ProductTypeEnum(str, Enum):
    """
    Type of gene product
    """
    PROTEIN = "PROTEIN"
    """
    Protein-coding gene
    """
    MIRNA = "MIRNA"
    """
    microRNA
    """
    LNCRNA = "LNCRNA"
    """
    Long non-coding RNA
    """
    SNORNA = "SNORNA"
    """
    Small nucleolar RNA
    """
    SNRNA = "SNRNA"
    """
    Small nuclear RNA
    """
    TRNA = "TRNA"
    """
    Transfer RNA
    """
    RRNA = "RRNA"
    """
    Ribosomal RNA
    """
    PIRNA = "PIRNA"
    """
    PIWI-interacting RNA
    """
    ANTISENSE_RNA = "ANTISENSE_RNA"
    """
    Antisense RNA
    """
    PSEUDOGENE = "PSEUDOGENE"
    """
    Pseudogene
    """
    OTHER_NCRNA = "OTHER_NCRNA"
    """
    Other non-coding RNA
    """


class GeneReviewStatusEnum(str, Enum):
    """
    Status of the gene review process
    """
    INITIALIZED = "INITIALIZED"
    """
    All annotations have action PENDING - review has been initialized but not started
    """
    IN_PROGRESS = "IN_PROGRESS"
    """
    At least one annotation is PENDING and at least one annotation is not PENDING - review is underway
    """
    DRAFT = "DRAFT"
    """
    No PENDING annotations, but may have validation warnings - review is complete but needs refinement
    """
    COMPLETE = "COMPLETE"
    """
    No PENDING annotations and no validation warnings - review is fully complete and validated
    """


class RuleTypeEnum(str, Enum):
    """
    Type of UniProt annotation rule
    """
    ARBA = "ARBA"
    """
    Association-Rule-Based Annotator rule (automatically mined)
    """
    UNIRULE = "UNIRULE"
    """
    Expert-curated UniRule
    """


class CuratedRuleStatusEnum(str, Enum):
    """
    Lifecycle status of a curated rule
    """
    DRAFT = "DRAFT"
    """
    Being written; a condition may still lack the data needed to evaluate it
    """
    PROPOSED = "PROPOSED"
    """
    Complete and checked; proposed to replace the listed sources
    """
    ACTIVE = "ACTIVE"
    """
    In use for annotation
    """
    RETIRED = "RETIRED"
    """
    No longer used
    """


class CuratedRuleConditionTypeEnum(str, Enum):
    """
    Kind of condition in a curated rule
    """
    INTERPRO = "INTERPRO"
    """
    InterPro entry (e.g., IPR005024)
    """
    PFAM = "PFAM"
    """
    Pfam family (e.g., PF03357)
    """
    PANTHER = "PANTHER"
    """
    PANTHER family or subfamily
    """
    FUNFAM = "FUNFAM"
    """
    CATH FunFam (e.g., 3.40.50.720:FF:000411)
    """
    CDD = "CDD"
    """
    NCBI Conserved Domain Database model (e.g., cd23940)
    """
    NCBIFAM = "NCBIFAM"
    """
    NCBIfam model (e.g., NF041005, TIGR00978)
    """
    TAXON = "TAXON"
    """
    Organism lineage includes this NCBITaxon (e.g., NCBITaxon:2759)
    """
    MODULE_CONTEXT = "MODULE_CONTEXT"
    """
    A module (MODULE: id) that must not be unsatisfiable in the organism or context (exclusion-only)
    """


class AnnotationSourceTypeEnum(str, Enum):
    """
    Kind of external annotation source
    """
    INTERPRO2GO = "INTERPRO2GO"
    """
    An InterPro2GO mapping (GO_REF:0000002)
    """
    ARBA = "ARBA"
    """
    A UniProt ARBA rule
    """
    UNIRULE = "UNIRULE"
    """
    A UniProt UniRule
    """
    OTHER = "OTHER"
    """
    Any other source
    """


class RuleProteinNameTypeEnum(str, Enum):
    """
    Which UniProt protein name slot a rule fills
    """
    RECOMMENDED = "RECOMMENDED"
    """
    Recommended name
    """
    ALTERNATIVE = "ALTERNATIVE"
    """
    Alternative name
    """
    SUBMISSION = "SUBMISSION"
    """
    Submitted name (TrEMBL)
    """


class RuleAnnotationKindEnum(str, Enum):
    """
    Kind of rule consequent
    """
    GO_TERM = "GO_TERM"
    """
    A GO annotation
    """
    PROTEIN_NAME = "PROTEIN_NAME"
    """
    A protein name text
    """
    EC_NUMBER = "EC_NUMBER"
    """
    An EC number (in a name or a catalytic activity)
    """
    CATALYTIC_ACTIVITY = "CATALYTIC_ACTIVITY"
    """
    A catalytic activity (Rhea reaction)
    """
    KEYWORD = "KEYWORD"
    """
    A UniProt keyword
    """
    OTHER = "OTHER"
    """
    Any other consequent
    """


class RuleAnnotationAssessmentEnum(str, Enum):
    """
    Assessment of a rule consequent against the proteins it matches
    """
    CORRECT = "CORRECT"
    """
    Correct for all or nearly all matched proteins
    """
    PARTIALLY_CORRECT = "PARTIALLY_CORRECT"
    """
    Correct for an identifiable subset of the matched proteins and incorrect for another (typically paralogs the conditions do not separate)
    """
    INCORRECT = "INCORRECT"
    """
    Incorrect for most matched proteins
    """
    TOO_GENERAL = "TOO_GENERAL"
    """
    True but less specific than the evidence supports
    """
    UNDECIDED = "UNDECIDED"
    """
    Not enough evidence to decide
    """


class RuleReviewStatusEnum(str, Enum):
    """
    Status of the rule review
    """
    PENDING = "PENDING"
    """
    Review has not been started
    """
    IN_PROGRESS = "IN_PROGRESS"
    """
    Review is underway
    """
    COMPLETE = "COMPLETE"
    """
    Review is complete
    """


class RuleMeaningEnum(str, Enum):
    """
    Whether a rule is a sensible biological statement
    """
    COHERENT = "COHERENT"
    """
    The condition sets select one biological unit, or closely related ones, and the consequent is the most informative term true of all of them
    """
    TRUE_BUT_UNINFORMATIVE = "TRUE_BUT_UNINFORMATIVE"
    """
    The consequent is true of what the sets select, but it is an umbrella term: the units carry more specific terms (descendants of the consequent) that say what they do. The remedy is to split toward those terms.
    """
    HETEROGENEOUS = "HETEROGENEOUS"
    """
    The sets select unrelated units and the consequent fits only some of them, or fits them for unrelated reasons (e.g. a term copied from a pathway mapping onto enzymes that do different things)
    """
    NOT_ASSESSED = "NOT_ASSESSED"
    """
    Not judged, with the reason in notes
    """


class BiologicalUnitKindEnum(str, Enum):
    """
    Kinds of biological unit a condition set can select
    """
    FAMILY = "FAMILY"
    """
    A protein family or subfamily
    """
    COMPLEX = "COMPLEX"
    """
    Subunits of one complex
    """
    PATHWAY = "PATHWAY"
    """
    Enzymes or components of one pathway
    """
    ARCHITECTURE = "ARCHITECTURE"
    """
    A domain architecture shared by several families
    """
    OTHER = "OTHER"
    """
    Something else, described in notes
    """


class UnitTermRelationEnum(str, Enum):
    """
    How a unit's most informative term relates to the rule's consequent
    """
    SAME_AS_CONSEQUENT = "SAME_AS_CONSEQUENT"
    """
    The consequent is already the most informative term
    """
    DESCENDANT_OF_CONSEQUENT = "DESCENDANT_OF_CONSEQUENT"
    """
    A more specific term under the consequent
    """
    OUTSIDE_CONSEQUENT = "OUTSIDE_CONSEQUENT"
    """
    A term that is not under the consequent (the consequent does not fit this unit)
    """
    NONE_KNOWN = "NONE_KNOWN"
    """
    No curated term was found for the unit
    """


class RuleReviewErrorTypeEnum(str, Enum):
    """
    Kinds of reasoning error found in rule reviews
    """
    WRONG_IDENTIFIER_MEANING = "WRONG_IDENTIFIER_MEANING"
    """
    An InterPro, FunFam, GO or EC identifier was given the name or meaning of a different entry
    """
    CONJUNCTION_IGNORED = "CONJUNCTION_IGNORED"
    """
    A condition was judged alone although the rule requires it together with other signatures or a taxon
    """
    REFUTED_BY_CURATED_ANNOTATION = "REFUTED_BY_CURATED_ANNOTATION"
    """
    A match called a false positive carries the annotation, or a descendant, on experimental or curated evidence
    """
    SIZE_AS_EVIDENCE = "SIZE_AS_EVIDENCE"
    """
    The number of condition sets, or a tool limit, was used as evidence that the annotation is wrong
    """
    GENERAL_IS_NOT_WRONG = "GENERAL_IS_NOT_WRONG"
    """
    A true but general or redundant consequent was treated as false
    """
    ONTOLOGY_MISREAD = "ONTOLOGY_MISREAD"
    """
    The GO hierarchy or a term's scope was misread (a descendant called unrelated, a non-descendant offered as more specific, a process term replaced by function terms)
    """
    UNEXAMINED_RULE = "UNEXAMINED_RULE"
    """
    A verdict was given on condition sets the review never recorded or read
    """
    MEANING_NOT_JUDGED = "MEANING_NOT_JUDGED"
    """
    The review checked that annotations were true but did not judge whether the rule is a meaningful or parsimonious biological statement
    """
    UNSUPPORTED_SOURCE = "UNSUPPORTED_SOURCE"
    """
    The claim cited the review's own notes, an AI research file, a missing file or an unresolvable reference as literature
    """
    TAXON_MISREAD = "TAXON_MISREAD"
    """
    Taxon conditions were misstated, or a restriction that keeps a set precise was called arbitrary
    """
    SAMPLE_OVERGENERALISED = "SAMPLE_OVERGENERALISED"
    """
    A count from reviewed (Swiss-Prot) entries, or one example, was generalised to everything the rule matches
    """
    LOW_RECALL_IS_NOT_WRONG = "LOW_RECALL_IS_NOT_WRONG"
    """
    Missing coverage (false negatives) was treated as making the rule's annotations false
    """
    STALE_RULE_VERSION = "STALE_RULE_VERSION"
    """
    The claim described a version of the rule that differs from the one served at retrieved_date
    """
    OTHER = "OTHER"
    """
    Another kind of error, described in the correction
    """


class RuleActionEnum(str, Enum):
    """
    Recommended action for the rule
    """
    ACCEPT = "ACCEPT"
    """
    Rule is correct and should be kept as-is
    """
    MODIFY = "MODIFY"
    """
    Rule needs modification (see suggested_modifications)
    """
    DEPRECATE = "DEPRECATE"
    """
    Rule should be removed or retired
    """
    SPLIT = "SPLIT"
    """
    Rule should be split into multiple more specific rules
    """
    WITHDRAWN = "WITHDRAWN"
    """
    UniProt no longer serves the rule (rule.withdrawn is true). This is a fact about the rule's state, not a judgement that it was wrong; use DEPRECATE for a rule that is still served and should be retired.
    """
    MERGE = "MERGE"
    """
    Rule should be merged with another related rule
    """
    UNDECIDED = "UNDECIDED"
    """
    Unable to determine appropriate action
    """


class ParsimonyEnum(str, Enum):
    """
    Assessment of rule parsimony (simplicity vs complexity)
    """
    PARSIMONIOUS = "PARSIMONIOUS"
    """
    Rule is appropriately simple - conditions are necessary and sufficient
    """
    ACCEPTABLE = "ACCEPTABLE"
    """
    Rule complexity is reasonable given the biological context
    """
    REDUNDANT = "REDUNDANT"
    """
    Some conditions are redundant and could be removed
    """
    OVERLY_COMPLEX = "OVERLY_COMPLEX"
    """
    Rule has unnecessary complexity that should be simplified
    """


class LiteratureSupportEnum(str, Enum):
    """
    Level of literature support for the rule
    """
    STRONG = "STRONG"
    """
    Multiple high-quality papers directly support the domain-function relationship
    """
    MODERATE = "MODERATE"
    """
    Some supporting evidence exists but not comprehensive
    """
    WEAK = "WEAK"
    """
    Limited evidence, mostly indirect or from computational studies
    """
    NONE = "NONE"
    """
    No literature support found
    """
    CONTRADICTED = "CONTRADICTED"
    """
    Literature contradicts the rule's predicted function
    """


class OverlapEnum(str, Enum):
    """
    Assessment of condition overlap/redundancy
    """
    NONE = "NONE"
    """
    Conditions are independent and non-overlapping
    """
    MINOR = "MINOR"
    """
    Slight overlap but conditions add meaningful specificity
    """
    SIGNIFICANT = "SIGNIFICANT"
    """
    Substantial overlap - conditions may be capturing the same thing
    """
    COMPLETE = "COMPLETE"
    """
    Conditions are essentially equivalent/redundant
    """


class SpecificityEnum(str, Enum):
    """
    Assessment of GO term specificity
    """
    TOO_BROAD = "TOO_BROAD"
    """
    GO term is too general - a more specific term should be used
    """
    APPROPRIATE = "APPROPRIATE"
    """
    GO term specificity matches the evidence
    """
    TOO_NARROW = "TOO_NARROW"
    """
    GO term is overly specific for what the domains predict
    """
    MISMATCHED = "MISMATCHED"
    """
    GO term is in wrong branch or aspect
    """


class TaxonomicScopeEnum(str, Enum):
    """
    Assessment of taxonomic restriction appropriateness
    """
    TOO_BROAD = "TOO_BROAD"
    """
    Taxon is too inclusive - should be restricted further
    """
    APPROPRIATE = "APPROPRIATE"
    """
    Taxonomic scope matches the domain's evolutionary distribution
    """
    TOO_NARROW = "TOO_NARROW"
    """
    Taxon is overly restrictive - function applies more broadly
    """
    MISSING = "MISSING"
    """
    Rule lacks necessary taxonomic restriction
    """
    UNNECESSARY = "UNNECESSARY"
    """
    Taxonomic restriction is not needed for this domain
    """


class ConditionTypeEnum(str, Enum):
    """
    Types of conditions in rule antecedents
    """
    INTERPRO = "INTERPRO"
    """
    InterPro domain/family
    """
    FUNFAM = "FUNFAM"
    """
    CATH FunFam functional family
    """
    PANTHER = "PANTHER"
    """
    PANTHER family
    """
    PFAM = "PFAM"
    """
    Pfam domain
    """
    TAXON = "TAXON"
    """
    Taxonomic constraint
    """
    SEQUENCE_LENGTH = "SEQUENCE_LENGTH"
    """
    Sequence length constraint
    """
    OTHER = "OTHER"
    """
    Other condition type
    """


class ProteinDatabaseEnum(str, Enum):
    """
    Protein database types for rule analysis
    """
    SWISSPROT = "SWISSPROT"
    """
    Swiss-Prot (reviewed, manually curated proteins)
    """
    TREMBL = "TREMBL"
    """
    TrEMBL (unreviewed, automatically annotated proteins)
    """
    UNIPROT = "UNIPROT"
    """
    Full UniProtKB (Swiss-Prot + TrEMBL)
    """


class InterProTypeEnum(str, Enum):
    """
    InterPro entry types categorizing protein signatures
    """
    FAMILY = "FAMILY"
    """
    Protein family (groups of proteins sharing similar sequence and function)
    """
    DOMAIN = "DOMAIN"
    """
    Protein domain (distinct functional or structural unit)
    """
    ACTIVE_SITE = "ACTIVE_SITE"
    """
    Active site (residues directly involved in catalysis)
    """
    BINDING_SITE = "BINDING_SITE"
    """
    Binding site (residues involved in binding substrates/ligands)
    """
    CONSERVED_SITE = "CONSERVED_SITE"
    """
    Conserved site (conserved residues with functional significance)
    """
    REPEAT = "REPEAT"
    """
    Repeat (short sequence motif that occurs multiple times)
    """
    HOMOLOGOUS_SUPERFAMILY = "HOMOLOGOUS_SUPERFAMILY"
    """
    Homologous superfamily (proteins with distant evolutionary relationships)
    """
    PTM = "PTM"
    """
    Post-translational modification site
    """


class OverlapInterpretationEnum(str, Enum):
    """
    Automated interpretation of domain overlap patterns
    """
    REDUNDANT = "REDUNDANT"
    """
    Very high overlap (Jaccard > 0.9), conditions are nearly identical
    """
    SUBSET = "SUBSET"
    """
    One condition is a subset of the other (containment > 0.95)
    """
    HIGH_OVERLAP = "HIGH_OVERLAP"
    """
    High overlap (Jaccard > 0.5), conditions are similar
    """
    MODERATE = "MODERATE"
    """
    Moderate overlap (0.2 < Jaccard <= 0.5)
    """
    LOW = "LOW"
    """
    Low overlap (Jaccard <= 0.2), conditions are mostly distinct
    """
    DISJOINT = "DISJOINT"
    """
    No overlap (intersection = 0), conditions are completely distinct
    """


class EntryTypeEnum(str, Enum):
    """
    Type of entry in a rule review (domain/family condition or GO term target)
    """
    INTERPRO = "INTERPRO"
    """
    InterPro entry (domain, family, repeat, etc.)
    """
    FUNFAM = "FUNFAM"
    """
    CATH FunFam (functional family from CATH database)
    """
    PANTHER = "PANTHER"
    """
    PANTHER family or subfamily
    """
    GO_TERM = "GO_TERM"
    """
    Gene Ontology term (annotation target)
    """


class EntryRelationshipEnum(str, Enum):
    """
    Type of relationship between entries in a rule
    """
    PREDICTS = "PREDICTS"
    """
    This entry predicts the target (this ⊆ target). Selected when containment_a_in_b is highest among {jaccard+0.05, containment_a_in_b, containment_b_in_a}.
    """
    PREDICTED_BY = "PREDICTED_BY"
    """
    This entry is predicted by the target (target ⊆ this). Selected when containment_b_in_a is highest among {jaccard+0.05, containment_a_in_b, containment_b_in_a}.
    """
    EQUIV = "EQUIV"
    """
    This entry is equivalent to the target (bidirectional high similarity). Selected when jaccard_boosted (jaccard + 0.05) is highest among {jaccard+0.05, containment_a_in_b, containment_b_in_a}.
    """


class GeneModelIssueTypeEnum(str, Enum):
    """
    Kind of gene model problem affecting a UniProt entry.
    """
    FUSED_GENE_MODEL = "FUSED_GENE_MODEL"
    """
    The predicted protein joins two or more separate (usually neighbouring) genes into one entry. Not for genuine biological fusions such as real chimeric genes or polyproteins.
    """
    SPLIT_GENE_MODEL = "SPLIT_GENE_MODEL"
    """
    One real gene is predicted as two or more entries; this entry is one fragment.
    """
    TRUNCATED_GENE_MODEL = "TRUNCATED_GENE_MODEL"
    """
    The model lacks part of the real protein (missing exons, early stop, incomplete assembly), so features such as catalytic residues may be absent from the sequence but present in the gene.
    """
    WRONG_START_SITE = "WRONG_START_SITE"
    """
    The model starts at the wrong initiation codon, adding or removing an N-terminal segment (e.g. a spurious or missing targeting peptide).
    """
    OTHER = "OTHER"
    """
    Another gene model problem; explain in the description.
    """


class GeneModelIssueStatusEnum(str, Enum):
    """
    How well established a gene model issue is.
    """
    SUSPECTED = "SUSPECTED"
    """
    Indicated by one line of evidence (e.g. length or domain architecture compared with orthologs) but not demonstrated.
    """
    CONFIRMED = "CONFIRMED"
    """
    Demonstrated by independent lines of evidence, e.g. the entry is tiled by separate genes of another assembly and those genes have independent phenotypes.
    """


class GeneModelEvidenceEnum(str, Enum):
    """
    Kinds of evidence for a gene model issue.
    """
    TILING = "TILING"
    """
    Separate proteins from an independent assembly or annotation of the same species align at near-identity to different, non-overlapping segments of the entry.
    """
    ADJACENT_GENES = "ADJACENT_GENES"
    """
    The components are neighbouring genes in the independent annotation.
    """
    GENETIC_SEPARATION = "GENETIC_SEPARATION"
    """
    Mutants in different components have different phenotypes, showing that the components act independently.
    """
    DOMAIN_ARCHITECTURE = "DOMAIN_ARCHITECTURE"
    """
    The entry combines domains from unrelated families, or lacks domains or catalytic residues conserved in its orthologs.
    """
    ORTHOLOG_COMPARISON = "ORTHOLOG_COMPARISON"
    """
    The entry's length or sequence diverges from its orthologs in a way best explained by a model error.
    """
    TRANSCRIPT_EVIDENCE = "TRANSCRIPT_EVIDENCE"
    """
    cDNA, RNA-seq or proteomic evidence for a different gene structure.
    """
    GENOMIC_SEQUENCE = "GENOMIC_SEQUENCE"
    """
    Translation of the genomic sequence around the locus recovers the missing exons, or shows where neighbouring genes were joined.
    """
    OTHER = "OTHER"
    """
    Another kind of evidence; explain in the issue description.
    """


class FunctionalIsoformTypeEnum(str, Enum):
    """
    Type of functional isoform or product. Distinguishes between different mechanisms that produce functionally distinct forms of a gene product.
    """
    SPLICE_VARIANT = "SPLICE_VARIANT"
    """
    Alternative splicing produces functionally distinct isoforms. Maps to one or more UniProt isoform IDs (e.g., P19544-1, P19544-2).
    """
    SPLICE_CLASS = "SPLICE_CLASS"
    """
    A class of splice variants that share functional properties. Groups multiple UniProt isoform IDs that have similar functions. Example: WT1 +KTS isoforms (multiple UniProt IDs) vs -KTS isoforms.
    """
    CLEAVAGE_PRODUCT = "CLEAVAGE_PRODUCT"
    """
    Post-translational proteolytic cleavage produces distinct peptides. Maps to UniProt chain IDs (PRO_NNNNNNN from FT PEPTIDE lines). Example: POMC cleavage into ACTH, alpha-MSH, beta-endorphin.
    """
    MODIFICATION_STATE = "MODIFICATION_STATE"
    """
    Post-translational modification creates functionally distinct forms. Example: Phosphorylated vs unphosphorylated forms with different activities.
    """
    CONFORMATIONAL_STATE = "CONFORMATIONAL_STATE"
    """
    Different conformational states with distinct functions. Example: GTP-bound vs GDP-bound forms of GTPases.
    """


class FunctionalIsoformMappingTypeEnum(str, Enum):
    """
    Type of identifier that a functional isoform maps to
    """
    UNIPROT_ISOFORM = "UNIPROT_ISOFORM"
    """
    UniProt isoform ID (e.g., P19544-1, Q07817-2)
    """
    UNIPROT_CHAIN = "UNIPROT_CHAIN"
    """
    UniProt chain/peptide ID from FT PEPTIDE (e.g., PRO_0000024969)
    """
    REFSEQ_PROTEIN = "REFSEQ_PROTEIN"
    """
    Versioned RefSeq protein accession (e.g., NP_001123538.1). Use when the isoform is not among the reviewed UniProt entry's isoforms.
    """
    UNIPROTKB_UNREVIEWED = "UNIPROTKB_UNREVIEWED"
    """
    Unreviewed UniProtKB (TrEMBL) accession carrying the isoform's sequence (e.g., B7ZCA0). Use when the reviewed entry lacks the isoform.
    """


class PredictedTermTypeEnum(str, Enum):
    """
    Type of predicted annotation term
    """
    EC = "EC"
    """
    Enzyme Commission number (e.g., EC:2.7.7.87)
    """
    GO_MF = "GO_MF"
    """
    GO Molecular Function term
    """
    GO_BP = "GO_BP"
    """
    GO Biological Process term
    """
    GO_CC = "GO_CC"
    """
    GO Cellular Component term
    """


class PredictionAssessmentEnum(str, Enum):
    """
    Assessment categories for computational predictions, based on de Crécy-Lagard et al. 2025 (PMID:40703034) Fig. 4.
    """
    COR = "COR"
    """
    Correct prediction - validated by literature/bioinformatic evidence as a genuinely novel correct prediction (CS=2)
    """
    CNN = "CNN"
    """
    Correct but Not Novel - the prediction matches an annotation already present in UniProt or in the training data. Not a novel discovery (CS=2)
    """
    LSP = "LSP"
    """
    Less Precise - the prediction is more generic than the existing annotation. Correct at a higher level but not informative (CS=2)
    """
    UNC = "UNC"
    """
    Uncertain - the prediction cannot be validated or refuted with available evidence. Requires additional experiments or data (CS=1)
    """
    PLI = "PLI"
    """
    Paralog Incorrect - wrong prediction due to failure to distinguish nonisofunctional paralogs within a protein superfamily (CS=0)
    """
    NPI = "NPI"
    """
    Nonparalog Incorrect - wrong prediction refuted by evidence: pathway absent in organism, activity belongs to a different gene, or published data contradict the prediction (CS=0)
    """
    REP = "REP"
    """
    Repetition - frequency-biased duplication of a common EC/GO term. The model assigns a high-frequency term (e.g., histidine kinase) to proteins with no sequence similarity to that family (CS=0)
    """


class PredictionErrorTypeEnum(str, Enum):
    """
    Types of errors that lead to incorrect functional predictions. The first block is based on Table 1 of de Crécy-Lagard et al. 2025 (PMID:40703034); the trailing values capture additional, recurrent failure patterns observed when evaluating sequence- and LLM-based function predictors (e.g. ProtNLM2, BioReason-Pro) that Table 1 does not name explicitly.
    """
    FAILURE_TO_CAPTURE_LITERATURE = "FAILURE_TO_CAPTURE_LITERATURE"
    """
    Type 1: Function is known and published but not captured in the database used for training. The protein is falsely labeled as unknown.
    """
    NAMING_INCONSISTENCY = "NAMING_INCONSISTENCY"
    """
    Type 2: Inconsistent naming of the same entity across databases leads to missed or incorrect propagation.
    """
    MULTIPLE_FUNCTIONS = "MULTIPLE_FUNCTIONS"
    """
    Type 3: Protein has multiple functions (fusion, moonlighting, promiscuity) and only one function is captured or a non-primary function is predicted.
    """
    CURATION_MISTAKE = "CURATION_MISTAKE"
    """
    Type 4: The training data contain an incorrect annotation from a biocuration error or an outdated annotation that has since been corrected.
    """
    EXPERIMENTAL_MISTAKE = "EXPERIMENTAL_MISTAKE"
    """
    Type 5: The training data are based on experimental findings that have been refuted or are inconclusive.
    """
    PARALOG_OVERANNOTATION = "PARALOG_OVERANNOTATION"
    """
    Type 6: Annotation wrongly propagated to a nonisofunctional paralog. The model fails to distinguish between paralogs with different substrate specificities or functions within the same superfamily.
    """
    FREQUENCY_BIAS = "FREQUENCY_BIAS"
    """
    The model makes predictions biased toward high-frequency labels in the training data, regardless of sequence features. Common with EC numbers like histidine kinase (2.7.13.3) or PTS transporter (2.7.1.69).
    """
    TRAINING_DATA_CONTAMINATION = "TRAINING_DATA_CONTAMINATION"
    """
    The prediction appears novel but the annotation was already present in the version of the database used to build the training set.
    """
    PATHWAY_CONTEXT_IGNORED = "PATHWAY_CONTEXT_IGNORED"
    """
    The model ignores metabolic/pathway context. The predicted activity requires a pathway that is absent from the organism's genome.
    """
    IN_VITRO_NOT_IN_VIVO = "IN_VITRO_NOT_IN_VIVO"
    """
    The predicted activity can be demonstrated in vitro but does not represent the in vivo biological function (e.g., promiscuous activity at orders of magnitude lower rate than the dedicated enzyme).
    """
    PSEUDOENZYME_OVERANNOTATION = "PSEUDOENZYME_OVERANNOTATION"
    """
    The model assigns the ancestral catalytic activity of a domain family to a member that retains the fold but has lost or degraded the catalytic residues (a pseudoenzyme), failing to detect substituted/missing active-site residues. E.g. predicting demethylase activity for a JmjC protein with a degenerate active site, chitinase activity for a member lacking the catalytic glutamate, or peroxidase activity for a peroxiredoxin that has lost its resolving cysteine and instead acts as a chaperone. A special case of MULTIPLE_FUNCTIONS / neofunctionalization where the divergence is specifically loss of catalysis.
    """
    LOCALIZATION_DEFAULT = "LOCALIZATION_DEFAULT"
    """
    The model defaults to a cytosolic/cytoplasmic subcellular localization when no transmembrane or signal-sequence features are detected, mislocalizing secreted, periplasmic, organellar (mitochondrial, ER, vacuolar), or membrane proteins. Tends to succeed only when a domain/family name explicitly encodes the compartment (e.g. BiP/KAR2 -> ER).
    """
    TAXON_CONSTRAINT_VIOLATION = "TAXON_CONSTRAINT_VIOLATION"
    """
    The predicted term is valid only in a lineage/kingdom different from the organism (e.g. animal-specific 'neuronal cell body' or adaptive-immune terms predicted for a plant or bacterial protein), reflecting homology transfer from a better-studied taxon. Distinct from PATHWAY_CONTEXT_IGNORED (a missing metabolic pathway) in that the violated constraint is taxonomic rather than pathway-level.
    """
    WRONG_INPUT_SEQUENCE = "WRONG_INPUT_SEQUENCE"
    """
    A data-pipeline error rather than a model-reasoning error: the predictor was supplied the wrong input (e.g. the sequence of a different gene), so every output describes the wrong protein. Recorded to distinguish upstream pipeline mistakes from genuine model mispredictions.
    """
    DOMAIN_ARCHITECTURE_MISMATCH = "DOMAIN_ARCHITECTURE_MISMATCH"
    """
    The predicted activity requires a domain, catalytic region, or complete architecture absent from the selected protein. Includes transfer of a multidomain donor's activity through a shared noncatalytic domain. Does not establish that the target is a fold-retaining pseudoenzyme, that its gene model is wrong, or that the historical model input differed.
    """
    COMPLEX_ACTIVITY_TRANSFER = "COMPLEX_ACTIVITY_TRANSFER"
    """
    Intrinsic catalytic activity of a molecular complex is assigned to a noncatalytic accessory subunit. Participation in the complex or its biological process does not establish that the subunit catalyzes the reaction.
    """


class ReferenceReplacementReasonEnum(str, Enum):
    """
    Reason for a manually verified identifier replacement, distinct from the empirical standing of a publication's findings.
    """
    DUPLICATE_RECORD = "DUPLICATE_RECORD"
    """
    Source record was deleted or merged as a duplicate of the target record.
    """
    REPLACED_RECORD = "REPLACED_RECORD"
    """
    The source authority explicitly replaced this record with the target record.
    """
    WRONG_IDENTIFIER = "WRONG_IDENTIFIER"
    """
    The original citation used the wrong identifier; the target identifies the intended paper.
    """


class ReferenceRelevanceEnum(str, Enum):
    """
    Reviewer's assessment of how relevant a reference is to the gene's function and review.
    """
    HIGH = "HIGH"
    """
    Directly establishes or strongly informs the gene's function, mechanism, process, or localization
    """
    MEDIUM = "MEDIUM"
    """
    Provides supporting or corroborating evidence for a function or annotation
    """
    LOW = "LOW"
    """
    Background or contextual only (e.g. family/pathway reviews, methods, or a passing mention)
    """
    NONE = "NONE"
    """
    Not relevant to this gene's function (a candidate for removal from the references)
    """


class ReferenceCorrectnessEnum(str, Enum):
    """
    Reviewer's overall manual assessment of a reference's trustworthiness, spanning both citation correctness (does the identifier point to the intended paper that supports its use) and scientific soundness (is that paper's claim reliable). Single-valued: record the most salient issue and elaborate in review_notes. Complements is_invalid (retracted/replaced) and full_text_request.
    """
    VERIFIED = "VERIFIED"
    """
    Identifier resolves to the intended paper, which supports how it is used, with no soundness concerns
    """
    UNVERIFIED = "UNVERIFIED"
    """
    Not yet manually checked (the default state)
    """
    WRONG_IDENTIFIER = "WRONG_IDENTIFIER"
    """
    Identifier resolves to a DIFFERENT paper than intended (e.g. a PMID pointing to an unrelated article)
    """
    MISCITED = "MISCITED"
    """
    Paper is correctly identified but does not actually support the claim it is cited for
    """
    DISPUTED = "DISPUTED"
    """
    Correctly cited, but the paper's central claim is contradicted or contested by other evidence
    """
    LOW_QUALITY = "LOW_QUALITY"
    """
    Correctly cited, but methodologically weak or preliminary; treat its conclusions with caution
    """


class FindingReviewStatusEnum(str, Enum):
    """
    Reviewer's assessment of the empirical standing of a specific finding (a statement extracted from a reference) in light of other evidence. Unlike ReferenceCorrectnessEnum, which judges a whole reference, this applies per finding: a paper may have some findings that stand and others that have been overturned. Use superseded_by to point to the reference(s) responsible.
    """
    CURRENT = "CURRENT"
    """
    The finding is consistent with the body of evidence and can be curated from
    """
    CORROBORATED = "CORROBORATED"
    """
    The finding is independently supported by additional evidence
    """
    DISPUTED = "DISPUTED"
    """
    The finding is contested or contradicted by other evidence, but not definitively refuted; curate with caution
    """
    OVERTURNED = "OVERTURNED"
    """
    The finding has been refuted or superseded by later, stronger evidence and should NOT be curated from; record the overturning reference(s) in superseded_by
    """
    UNVERIFIED = "UNVERIFIED"
    """
    The finding has not yet been manually assessed (default)
    """


class KnowledgeGapKindEnum(str, Enum):
    """
    The kind of ignorance a knowledge gap represents, which determines who can resolve it. A single gap may carry several values when it is a blend.
    """
    BIOLOGY = "BIOLOGY"
    """
    Nobody knows; resolvable only by new experiments. This is the unknome and the primary target of the Function Knowledge Gaps project.
    """
    CURATION = "CURATION"
    """
    The knowledge exists in the literature but is not yet annotated, or is annotated too generically. Resolvable by curation.
    """
    ONTOLOGY = "ONTOLOGY"
    """
    The knowledge exists but no GO/ontology term can express it (e.g. "structural subunit of complex X", or a novel activity). Resolvable by ontology development; usually paired with proposed_new_terms.
    """


class KnowledgeGapAspectEnum(str, Enum):
    """
    Which GO aspect (or pattern) is dark for a knowledge gap. Most "dark" genes are not uniformly dark.
    """
    MF_DARK = "MF_DARK"
    """
    Process/location known, molecular mechanism unknown. The most common and most insidious case — rich BP/CC make the gene look known. The "protein binding" smell lives here.
    """
    BP_DARK = "BP_DARK"
    """
    An activity is known but not what it is for (common in microbial/plant metabolism).
    """
    CC_DARK = "CC_DARK"
    """
    Function known, but where/when unknown.
    """
    WHOLLY_DARK = "WHOLLY_DARK"
    """
    Only root terms / IEA / "protein binding" survive review (the deep unknome).
    """
    RESIDUAL_SUBGAP = "RESIDUAL_SUBGAP"
    """
    The core function is textbook-solid, but one sharp, load-bearing mechanistic hole remains (e.g. an unidentified GEF/GAP, a catalysis-independent scaffolding mechanism, an unidentified recruit). Easy to miss because the gene looks finished.
    """


class NoDataCaseEnum(str, Enum):
    """
    Why an ND (No biological Data available) annotation has no data. See projects/NO_DATA.md for the taxonomy and worked examples. Bookkeeping artifacts (bulk dates, paralog asymmetry) are not a case of their own: re-check them and assign one of these values.
    """
    STALE = "STALE"
    """
    N1. Literature on this gene product, in this species, now identifies a function in this aspect (published after the ND, or missed by the search). The ND no longer holds: REMOVE it and add the supported term.
    """
    INFERABLE = "INFERABLE"
    """
    N2. Nothing has been published on this gene product in this species, but the function is clear from well-characterized orthologs (usually carried by IBA/ISO/ISS rows). The ND is correct: ACCEPT. Not a knowledge gap.
    """
    EXISTENCE = "EXISTENCE"
    """
    N3. Whether a functional gene product exists at all is the open question (sORF/uORF/alternative-frame peptides, dubious ORFs, lineage-restricted ORFs). The ND is correct: ACCEPT, with a BIOLOGY knowledge gap that states the existence question.
    """
    TRUE_GAP = "TRUE_GAP"
    """
    N4. Nobody knows: no experiment and no defensible inference assigns a term in this aspect. The ND is correct: ACCEPT, with a BIOLOGY knowledge gap whose dark_aspect matches the ND aspect.
    """
    ONTOLOGY_BLOCKED = "ONTOLOGY_BLOCKED"
    """
    N5. Literature on this gene identifies its role but no fitting GO term was available (typically structural or accessory subunits). MODIFY to the expressible term, or to an NTR with a proposed_new_terms entry.
    """
    NEGATIVE = "NEGATIVE"
    """
    N6. The expected function was tested and ruled out (usually alongside a NOT row). A negative result identifies no function, so the ND is correct: ACCEPT.
    """


class KnowledgeGapStatusEnum(str, Enum):
    """
    Lifecycle status of a knowledge gap, tracking progress toward resolution.
    """
    OPEN = "OPEN"
    """
    Unresolved and not under active, evidence-producing investigation.
    """
    NARROWING = "NARROWING"
    """
    Under active investigation with emerging but still incomplete evidence.
    """
    CLOSING = "CLOSING"
    """
    Function-defining evidence exists (e.g. recent preprints) but has not yet propagated to peer-reviewed, GO-curated form.
    """
    RESOLVED = "RESOLVED"
    """
    The gap has been closed; retained for provenance/history.
    """


class PublicationTypeEnum(str, Enum):
    """
    The kind of publication or source a reference is. For PMIDs this is inferred from the PubMed publication-type ('PT') metadata; for non-literature references it is inferred from the identifier scheme. Used to test hypotheses about which evidence sources (primary papers, reviews, abstracts, deep research) suffice for GO annotation review.
    """
    PRIMARY_RESEARCH = "PRIMARY_RESEARCH"
    """
    An original/primary research article reporting new experimental or observational results (PubMed 'Journal Article' without a more specific review/secondary type).
    """
    REVIEW = "REVIEW"
    """
    A narrative review article that synthesizes prior literature (PubMed PT 'Review'). Reviews often carry phylogenetic/comparative reasoning and broad functional context.
    """
    SYSTEMATIC_REVIEW = "SYSTEMATIC_REVIEW"
    """
    A systematic review (PubMed PT 'Systematic Review').
    """
    META_ANALYSIS = "META_ANALYSIS"
    """
    A meta-analysis combining results across studies (PubMed PT 'Meta-Analysis').
    """
    COMMENT_EDITORIAL = "COMMENT_EDITORIAL"
    """
    A comment, editorial, letter, or news item (PubMed PT 'Comment', 'Editorial', 'Letter', 'News').
    """
    CASE_REPORT = "CASE_REPORT"
    """
    A clinical case report (PubMed PT 'Case Reports').
    """
    PREPRINT = "PREPRINT"
    """
    A preprint or other not-yet-peer-reviewed manuscript (PubMed PT 'Preprint').
    """
    DATABASE = "DATABASE"
    """
    A database record or curated method reference rather than a narrative publication (e.g. a GO_REF, Reactome pathway, or UniProt entry).
    """
    BIOINFORMATICS = "BIOINFORMATICS"
    """
    A local ad-hoc bioinformatics analysis carried out for this review, referenced via a 'file:' identifier (e.g. a bioinformatics RESULTS.md).
    """
    DEEP_RESEARCH = "DEEP_RESEARCH"
    """
    An external narrative source reproduced verbatim in the gene folder and referenced via a 'file:' identifier (GENE-deep-research-PROVIDER.md). Usually an AI/LLM deep-research report (falcon, perplexity, affinage), but also a MOD's hand-written gene description (wormbase, flybase, sgd, ...); the file's frontmatter records its authorship.
    """
    OTHER = "OTHER"
    """
    A publication or source that does not fit the other categories.
    """
    UNKNOWN = "UNKNOWN"
    """
    The publication type could not be determined (e.g. PubMed metadata unavailable).
    """


class GoCamReviewStatusEnum(str, Enum):
    """
    Progress state of a GO-CAM model review.
    """
    DRAFT = "DRAFT"
    """
    Review started; activities not yet fully assessed.
    """
    IN_PROGRESS = "IN_PROGRESS"
    """
    Some activities reviewed; review ongoing.
    """
    COMPLETE = "COMPLETE"
    """
    All activities reviewed.
    """


class GoCamClaimVerdictEnum(str, Enum):
    """
    Forensic-review verdict for a GO-CAM activity, mirroring the OK / UNCERTAIN / WRONG scale used for claim validation: does the asserted activity hold up against the cited evidence and GO-CAM best practice?
    """
    OK = "OK"
    """
    The activity is well supported and follows best practice (correct MF specificity, correct causal/has-input usage, adequate evidence).
    """
    UNCERTAIN = "UNCERTAIN"
    """
    Defensible but imprecise or under-supported; a minor best-practice or evidence issue that needs qualification.
    """
    WRONG = "WRONG"
    """
    The activity contradicts the evidence or violates a hard best-practice rule (e.g. wrong causal directionality, a function on the wrong gene product). A binding-only activity whose binding is supported is UNCERTAIN, not WRONG.
    """


class GoCamConsistencyEnum(str, Enum):
    """
    How a GO-CAM activity relates to the corresponding gene's annotation review (genes/**/<gene>-ai-review.yaml).
    """
    CONSISTENT = "CONSISTENT"
    """
    The activity's function matches an accepted core function in the gene review.
    """
    MORE_SPECIFIC = "MORE_SPECIFIC"
    """
    The activity asserts a more specific function than the gene review.
    """
    MORE_GENERAL = "MORE_GENERAL"
    """
    The activity asserts a more general function than the gene review.
    """
    RELATED = "RELATED"
    """
    Same general area but neither a clean subsumption nor a match.
    """
    CONFLICT = "CONFLICT"
    """
    The activity asserts a function the gene review removed, negated, or marked as over-annotated.
    """
    NOT_IN_REVIEW = "NOT_IN_REVIEW"
    """
    The function is not represented in the gene review (candidate gap).
    """
    NO_GENE_REVIEW = "NO_GENE_REVIEW"
    """
    No gene review exists yet for this gene product.
    """


class GoCamQcFlagEnum(str, Enum):
    """
    Specific GO-CAM best-practice issues observed for an activity. Derived from the GO-CAM annotation best-practice checklist (see gocams/BEST_PRACTICE.md).
    """
    BINDING_AS_FUNCTION = "BINDING_AS_FUNCTION"
    """
    Molecular function is a bare 'binding' term with no functional consequence specified (use catalytic/receptor/adaptor/sequestering MF).
    """
    GENERIC_MF = "GENERIC_MF"
    """
    An overly generic MF term is used where a specific child term applies.
    """
    WRONG_MF_TERM = "WRONG_MF_TERM"
    """
    The MF term is wrong rather than vague: the gene product does not have the asserted activity (e.g. a too-specific or lateral term), so the fix is a different term, possibly a parent. Pairs with a WRONG_TERM source defect.
    """
    HAS_INPUT_MISUSE = "HAS_INPUT_MISUSE"
    """
    'has input' used incorrectly, e.g. a receptor's ligand or a TF's DNA instead of the substrate/target gene/downstream effector.
    """
    DIRECT_VS_INDIRECT_CAUSAL = "DIRECT_VS_INDIRECT_CAUSAL"
    """
    Direct regulation asserted for a multi-step (indirect) mechanism, or vice versa.
    """
    INCORRECT_DIRECTIONALITY = "INCORRECT_DIRECTIONALITY"
    """
    Causal edge directionality (subject -> object) appears reversed.
    """
    WRONG_CAUSAL_SIGN = "WRONG_CAUSAL_SIGN"
    """
    A causal edge has the wrong sign (positive where the evidence shows inhibition, or vice versa). Pairs with a WRONG_CAUSAL_RELATION source defect.
    """
    MISSING_LOCATION = "MISSING_LOCATION"
    """
    Activity lacks an 'occurs in' cellular component.
    """
    MISSING_PROCESS = "MISSING_PROCESS"
    """
    Activity is not connected to a biological process via 'part of'.
    """
    ORPHAN_ACTIVITY = "ORPHAN_ACTIVITY"
    """
    Activity has no causal connections to the rest of the model.
    """
    MISSING_EVIDENCE = "MISSING_EVIDENCE"
    """
    An activity or relationship lacks an evidence code / reference.
    """
    COMPLEX_SUBUNIT_REPRESENTATION = "COMPLEX_SUBUNIT_REPRESENTATION"
    """
    Complex represented with a complex term where a specific active subunit is known (or vice versa).
    """
    UNRESOLVED_COMPARTMENT = "UNRESOLVED_COMPARTMENT"
    """
    The activity's 'occurs in' term cannot be traced through is_a/part_of to any distinct spatial compartment (organelle lumen or membrane, cytosol, plasma membrane, extracellular region). The location may be obvious from context, e.g. chromatin (GO places chromosome outside the nucleus), but the model does not state it. See projects/GOCAM_COMPARTMENTS.md.
    """
    NONADJACENT_COMPARTMENTS = "NONADJACENT_COMPARTMENTS"
    """
    A causal edge from or to this activity connects compartments that do not share a boundary (e.g. cytosol directly to extracellular region, plasma membrane directly to nuclear lumen), implying a missing transport, secretion or translocation step or a wrong 'occurs in'. See projects/GOCAM_COMPARTMENTS.md.
    """



class SupportingText(ConfiguredBaseModel):
    """
    A source, and optionally a quote from it. A supporting_text is checked word for word against the cached source its reference_id names. Leave it out when no cached source says it, and give the citation alone.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://ai4curation.io/ai-gene-review/evidence'})

    reference_id: str = Field(default=..., description="""The source quoted or cited: a CURIE (PMID:, DOI:, Reactome:), a file in the repository (file:), or a web page with a committed copy (url:).""", json_schema_extra = { "linkml_meta": {'domain_of': ['SupportingText', 'ReferenceReplacement'],
         'implements': ['dcterms:references']} })
    supporting_text: Optional[str] = Field(default=None, description="""Supporting text from the publication. This should be exact substrings. Different substrings can be broken up by '...'s. These substrings will be checked against the actual text of the paper. The value must contain verbatim source text, not an empty string or editorial commentary alone. Square brackets may interpolate editorial clarification inside a real quote; bracketed scientific notation from the source remains literal. Omit this optional field when no source quotation is being asserted. For example, you can say '...[CFAP300 shows] transport within cilia is IFT dependent...'""", json_schema_extra = { "linkml_meta": {'domain_of': ['SupportingText', 'EvidenceItem', 'Finding'],
         'implements': ['oa:exact'],
         'recommended': True} })
    reference_section_type: Optional[ManuscriptSection] = Field(default=None, description="""Type of section in the reference (e.g., 'ABSTRACT', 'METHODS', 'RESULTS', 'DISCUSSION')""", json_schema_extra = { "linkml_meta": {'domain_of': ['SupportingText', 'Finding'], 'recommended': True} })
    record_section: Optional[list[str]] = Field(default=None, description="""For a quote from a database record (currently a cached UniProt record: a flat file, `file:...-uniprot.txt`, or a UniSave snapshot, `file:...-record-evidence.yaml`), the section(s) of the record the quote comes from, as the line code followed, where the line code has one, by its topic: the comment topic for `CC` (e.g. `CC:CAUTION`, `CC:FUNCTION`, `CC:SUBCELLULAR LOCATION`), the feature key for `FT` (e.g. `FT:BINDING`), the database for `DR` (e.g. `DR:Pfam`), and `REF` for a citation block. Plain line codes are used otherwise (e.g. `DE`, `KW`). A quote whose `...`-separated parts come from different sections lists each once, in order. A quote whose text occurs in several sections (a short phrase found in both a keyword and a comment) has no established section and is left without a value. This is the database-record counterpart of `reference_section_type`, which describes manuscript sections. The value is derived from the cited file, so fill it with `just backfill-record-sections` rather than by hand; validation warns when a stated value disagrees with the cited file.""", json_schema_extra = { "linkml_meta": {'domain_of': ['SupportingText', 'Finding']} })
    support_role: Optional[SupportRoleEnum] = Field(default=None, description="""How this quote bears on the annotated term or core activity it sits under (on a reference's finding, the finding's statement). Absent means SUPPORTS: evidence for the term. Unlike `record_section`, which is derived from the cited file, this records the curator's intent, which no check can work out. Use CONSISTENT_WITH for a source that agrees with the term but is not evidence for it (typically a UniProt name, keyword or ARBA statement), and CONTRADICTS for a quote that stands against the term, including the keyword or ARBA line a wrong annotation rests on. What counts as evidence for the row's verdict: a SUPPORTS item always; a CONTRADICTS item on a REMOVE, MARK_AS_OVER_ANNOTATED or MODIFY row (a sign or lateral correction included), where it is the case for rejecting the term as written; on a NOT (negated) row, whose claim is the opposite of its term, a CONTRADICTS item counts unless the verdict withdraws the negation (REMOVE, MARK_AS_OVER_ANNOTATED), so refining a NOT term with MODIFY keeps it; a CONSISTENT_WITH item never. A UniProt label quote declared CONSISTENT_WITH or CONTRADICTS does not raise the per-quote label warnings, but is still a label, so it never clears `uniprot_quote_label_only_support`; a quote of only `DR   GO;` lines stays an error whatever its role. Prefer dropping a quote that repeats evidence already cited over declaring a role for it.""", json_schema_extra = { "linkml_meta": {'domain_of': ['SupportingText', 'Finding']} })

    @field_validator('record_section')
    def pattern_record_section(cls, v):
        pattern=re.compile(r"^(?:REF|[A-Z]{2}(?::[A-Za-z0-9][A-Za-z0-9 ,/_.()-]*)?)$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.match(element):
                    err_msg = f"Invalid record_section format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.match(v):
            err_msg = f"Invalid record_section format: {v}"
            raise ValueError(err_msg)
        return v


class QuotedText(SupportingText):
    """
    A source and the quote from it, for records where a bare citation is not enough.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://ai4curation.io/ai-gene-review/evidence',
         'slot_usage': {'supporting_text': {'name': 'supporting_text',
                                            'required': True}}})

    reference_id: str = Field(default=..., description="""The source quoted or cited: a CURIE (PMID:, DOI:, Reactome:), a file in the repository (file:), or a web page with a committed copy (url:).""", json_schema_extra = { "linkml_meta": {'domain_of': ['SupportingText', 'ReferenceReplacement'],
         'implements': ['dcterms:references']} })
    supporting_text: str = Field(default=..., description="""Supporting text from the publication. This should be exact substrings. Different substrings can be broken up by '...'s. These substrings will be checked against the actual text of the paper. The value must contain verbatim source text, not an empty string or editorial commentary alone. Square brackets may interpolate editorial clarification inside a real quote; bracketed scientific notation from the source remains literal. Omit this optional field when no source quotation is being asserted. For example, you can say '...[CFAP300 shows] transport within cilia is IFT dependent...'""", json_schema_extra = { "linkml_meta": {'domain_of': ['SupportingText', 'EvidenceItem', 'Finding'],
         'implements': ['oa:exact'],
         'recommended': True} })
    reference_section_type: Optional[ManuscriptSection] = Field(default=None, description="""Type of section in the reference (e.g., 'ABSTRACT', 'METHODS', 'RESULTS', 'DISCUSSION')""", json_schema_extra = { "linkml_meta": {'domain_of': ['SupportingText', 'Finding'], 'recommended': True} })
    record_section: Optional[list[str]] = Field(default=None, description="""For a quote from a database record (currently a cached UniProt record: a flat file, `file:...-uniprot.txt`, or a UniSave snapshot, `file:...-record-evidence.yaml`), the section(s) of the record the quote comes from, as the line code followed, where the line code has one, by its topic: the comment topic for `CC` (e.g. `CC:CAUTION`, `CC:FUNCTION`, `CC:SUBCELLULAR LOCATION`), the feature key for `FT` (e.g. `FT:BINDING`), the database for `DR` (e.g. `DR:Pfam`), and `REF` for a citation block. Plain line codes are used otherwise (e.g. `DE`, `KW`). A quote whose `...`-separated parts come from different sections lists each once, in order. A quote whose text occurs in several sections (a short phrase found in both a keyword and a comment) has no established section and is left without a value. This is the database-record counterpart of `reference_section_type`, which describes manuscript sections. The value is derived from the cited file, so fill it with `just backfill-record-sections` rather than by hand; validation warns when a stated value disagrees with the cited file.""", json_schema_extra = { "linkml_meta": {'domain_of': ['SupportingText', 'Finding']} })
    support_role: Optional[SupportRoleEnum] = Field(default=None, description="""How this quote bears on the annotated term or core activity it sits under (on a reference's finding, the finding's statement). Absent means SUPPORTS: evidence for the term. Unlike `record_section`, which is derived from the cited file, this records the curator's intent, which no check can work out. Use CONSISTENT_WITH for a source that agrees with the term but is not evidence for it (typically a UniProt name, keyword or ARBA statement), and CONTRADICTS for a quote that stands against the term, including the keyword or ARBA line a wrong annotation rests on. What counts as evidence for the row's verdict: a SUPPORTS item always; a CONTRADICTS item on a REMOVE, MARK_AS_OVER_ANNOTATED or MODIFY row (a sign or lateral correction included), where it is the case for rejecting the term as written; on a NOT (negated) row, whose claim is the opposite of its term, a CONTRADICTS item counts unless the verdict withdraws the negation (REMOVE, MARK_AS_OVER_ANNOTATED), so refining a NOT term with MODIFY keeps it; a CONSISTENT_WITH item never. A UniProt label quote declared CONSISTENT_WITH or CONTRADICTS does not raise the per-quote label warnings, but is still a label, so it never clears `uniprot_quote_label_only_support`; a quote of only `DR   GO;` lines stays an error whatever its role. Prefer dropping a quote that repeats evidence already cited over declaring a role for it.""", json_schema_extra = { "linkml_meta": {'domain_of': ['SupportingText', 'Finding']} })

    @field_validator('record_section')
    def pattern_record_section(cls, v):
        pattern=re.compile(r"^(?:REF|[A-Z]{2}(?::[A-Za-z0-9][A-Za-z0-9 ,/_.()-]*)?)$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.match(element):
                    err_msg = f"Invalid record_section format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.match(v):
            err_msg = f"Invalid record_section format: {v}"
            raise ValueError(err_msg)
        return v


class SupportingTextInReference(SupportingText):
    """
    A source and quote in a gene review, which may also ask for the full text.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://ai4curation.io/ai-gene-review/evidence',
         'slot_usage': {'full_text_request': {'description': 'Asks someone with the '
                                                             'full text to check a '
                                                             'claim. The quote is '
                                                             'still checked against '
                                                             'the cache, and one that '
                                                             'is not found is an '
                                                             'error; leave '
                                                             'supporting_text out and '
                                                             'use claims_to_check '
                                                             'instead. If the quote '
                                                             'exactly matches a signed '
                                                             'excerpt, or '
                                                             '(VERIFY_SNIPPET_IN_CONTEXT '
                                                             'only) validates against '
                                                             'cached full text, the '
                                                             'request is resolved and '
                                                             'validation says it can '
                                                             'be removed. A quote read '
                                                             'from a PDF that cannot '
                                                             'be cached belongs in '
                                                             'supporting_text_fulltext.',
                                              'name': 'full_text_request'}}})

    supporting_text_fulltext: Optional[str] = Field(default=None, description="""Supporting text from the full-text PDF when the full text cannot be committed to the repository. This is an interim solution for cases where we have access to full text but cannot share it publicly. Unlike supporting_text, this field is not validated against cached publication text.""", json_schema_extra = { "linkml_meta": {'domain_of': ['SupportingTextInReference']} })
    full_text_request: Optional[FullTextRequest] = Field(default=None, description="""Asks someone with the full text to check a claim. The quote is still checked against the cache, and one that is not found is an error; leave supporting_text out and use claims_to_check instead. If the quote exactly matches a signed excerpt, or (VERIFY_SNIPPET_IN_CONTEXT only) validates against cached full text, the request is resolved and validation says it can be removed. A quote read from a PDF that cannot be cached belongs in supporting_text_fulltext.""", json_schema_extra = { "linkml_meta": {'domain_of': ['SupportingTextInReference']} })
    reference_id: str = Field(default=..., description="""The source quoted or cited: a CURIE (PMID:, DOI:, Reactome:), a file in the repository (file:), or a web page with a committed copy (url:).""", json_schema_extra = { "linkml_meta": {'domain_of': ['SupportingText', 'ReferenceReplacement'],
         'implements': ['dcterms:references']} })
    supporting_text: Optional[str] = Field(default=None, description="""Supporting text from the publication. This should be exact substrings. Different substrings can be broken up by '...'s. These substrings will be checked against the actual text of the paper. The value must contain verbatim source text, not an empty string or editorial commentary alone. Square brackets may interpolate editorial clarification inside a real quote; bracketed scientific notation from the source remains literal. Omit this optional field when no source quotation is being asserted. For example, you can say '...[CFAP300 shows] transport within cilia is IFT dependent...'""", json_schema_extra = { "linkml_meta": {'domain_of': ['SupportingText', 'EvidenceItem', 'Finding'],
         'implements': ['oa:exact'],
         'recommended': True} })
    reference_section_type: Optional[ManuscriptSection] = Field(default=None, description="""Type of section in the reference (e.g., 'ABSTRACT', 'METHODS', 'RESULTS', 'DISCUSSION')""", json_schema_extra = { "linkml_meta": {'domain_of': ['SupportingText', 'Finding'], 'recommended': True} })
    record_section: Optional[list[str]] = Field(default=None, description="""For a quote from a database record (currently a cached UniProt record: a flat file, `file:...-uniprot.txt`, or a UniSave snapshot, `file:...-record-evidence.yaml`), the section(s) of the record the quote comes from, as the line code followed, where the line code has one, by its topic: the comment topic for `CC` (e.g. `CC:CAUTION`, `CC:FUNCTION`, `CC:SUBCELLULAR LOCATION`), the feature key for `FT` (e.g. `FT:BINDING`), the database for `DR` (e.g. `DR:Pfam`), and `REF` for a citation block. Plain line codes are used otherwise (e.g. `DE`, `KW`). A quote whose `...`-separated parts come from different sections lists each once, in order. A quote whose text occurs in several sections (a short phrase found in both a keyword and a comment) has no established section and is left without a value. This is the database-record counterpart of `reference_section_type`, which describes manuscript sections. The value is derived from the cited file, so fill it with `just backfill-record-sections` rather than by hand; validation warns when a stated value disagrees with the cited file.""", json_schema_extra = { "linkml_meta": {'domain_of': ['SupportingText', 'Finding']} })
    support_role: Optional[SupportRoleEnum] = Field(default=None, description="""How this quote bears on the annotated term or core activity it sits under (on a reference's finding, the finding's statement). Absent means SUPPORTS: evidence for the term. Unlike `record_section`, which is derived from the cited file, this records the curator's intent, which no check can work out. Use CONSISTENT_WITH for a source that agrees with the term but is not evidence for it (typically a UniProt name, keyword or ARBA statement), and CONTRADICTS for a quote that stands against the term, including the keyword or ARBA line a wrong annotation rests on. What counts as evidence for the row's verdict: a SUPPORTS item always; a CONTRADICTS item on a REMOVE, MARK_AS_OVER_ANNOTATED or MODIFY row (a sign or lateral correction included), where it is the case for rejecting the term as written; on a NOT (negated) row, whose claim is the opposite of its term, a CONTRADICTS item counts unless the verdict withdraws the negation (REMOVE, MARK_AS_OVER_ANNOTATED), so refining a NOT term with MODIFY keeps it; a CONSISTENT_WITH item never. A UniProt label quote declared CONSISTENT_WITH or CONTRADICTS does not raise the per-quote label warnings, but is still a label, so it never clears `uniprot_quote_label_only_support`; a quote of only `DR   GO;` lines stays an error whatever its role. Prefer dropping a quote that repeats evidence already cited over declaring a role for it.""", json_schema_extra = { "linkml_meta": {'domain_of': ['SupportingText', 'Finding']} })

    @field_validator('record_section')
    def pattern_record_section(cls, v):
        pattern=re.compile(r"^(?:REF|[A-Z]{2}(?::[A-Za-z0-9][A-Za-z0-9 ,/_.()-]*)?)$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.match(element):
                    err_msg = f"Invalid record_section format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.match(v):
            err_msg = f"Invalid record_section format: {v}"
            raise ValueError(err_msg)
        return v


class FullTextRequest(ConfiguredBaseModel):
    """
    A request for someone with access to a publication's full text to check a claim. Shared with the other mechs (mechmaker evidence model). Only the request is stored; availability is worked out from the publications cache, and resolution from whether the quote matches a signed excerpt or (for VERIFY_SNIPPET_IN_CONTEXT only) validates against cached full text.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://ai4curation.io/ai-gene-review/evidence'})

    reason: FullTextRequestReason = Field(default=..., description="""What the full text is needed for.""", json_schema_extra = { "linkml_meta": {'domain_of': ['FullTextRequest',
                       'ReferenceProteomeAssessment',
                       'AlternativeRecord',
                       'ReferenceReplacement',
                       'Review',
                       'ConsistencyException']} })
    note: Optional[str] = Field(default=None, description="""Free-text detail for whoever takes the request on.""", json_schema_extra = { "linkml_meta": {'domain_of': ['FullTextRequest', 'ResidueMapping']} })
    claims_to_check: Optional[list[str]] = Field(default=None, description="""Specific claims that whoever has the full text should check against it. Each listed claim is a target for an excerpt.""", json_schema_extra = { "linkml_meta": {'domain_of': ['FullTextRequest'],
         'examples': [{'value': 'APEX1 knockdown reduces AP endonuclease activity in '
                                'nuclear extracts'},
                      {'value': 'the Fig. 3B localisation is nuclear, not '
                                'cytoplasmic'}]} })
    requested_by: Optional[str] = Field(default=None, description="""Who raised the request (an ORCID, GitHub handle or agent name).""", json_schema_extra = { "linkml_meta": {'domain_of': ['FullTextRequest']} })
    status: Optional[FullTextRequestStatus] = Field(default=FullTextRequestStatus.OPEN, description="""OPEN until someone finds the full text cannot be obtained. Resolved is never stored: it is worked out from validation.""", json_schema_extra = { "linkml_meta": {'domain_of': ['FullTextRequest',
                       'GeneReview',
                       'ReferenceProteomeAssessment',
                       'GeneModelIssue',
                       'ModuleReview',
                       'Conformance',
                       'GoCamReview',
                       'KnowledgeGap',
                       'RuleReview',
                       'CuratedRule',
                       'PredictionReview'],
         'ifabsent': 'string(OPEN)'} })


class EvidenceItem(ConfiguredBaseModel):
    """
    A lightweight citable source for module-level assertions. The source may be a PMID, DOI, database record, local file, pathway record, issue, or any other citable artifact. A supporting_text is checked word for word against the cached source its source_id names (ai_gene_review.validation.quote_check), using the same matcher as gene reviews. A source with no cached text (GO, PANTHER, ...) can be cited but not quoted.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://ai4curation.io/ai-gene-review/evidence'})

    source_id: str = Field(default=..., description="""Identifier for the evidence source, e.g. PMID:123456, DOI:..., Reactome:R-HSA-..., MetaCyc:..., file:...""", json_schema_extra = { "linkml_meta": {'domain_of': ['EvidenceItem', 'PropagationSource', 'ReplacedAnnotationSource']} })
    title: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['EvidenceItem',
                       'Reference',
                       'ModuleReview',
                       'ExecutableModel',
                       'GoCamAssociation',
                       'GoCamReview',
                       'CuratedRule']} })
    statement: Optional[str] = Field(default=None, description="""The assertion this evidence supports in this module.""", json_schema_extra = { "linkml_meta": {'domain_of': ['EvidenceItem', 'Finding']} })
    supporting_text: Optional[str] = Field(default=None, description="""Optional quote or excerpt from the evidence source.""", json_schema_extra = { "linkml_meta": {'domain_of': ['SupportingText', 'EvidenceItem', 'Finding']} })
    url: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['EvidenceItem']} })
    notes: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['EvidenceItem',
                       'Descriptor',
                       'ComplexUnit',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModuleNode',
                       'Conformance',
                       'ModulePart',
                       'ModuleVariantSet',
                       'ModuleAnnoton',
                       'GoCamAssociation',
                       'Decomposition',
                       'ModuleAssociation',
                       'GoCamReview',
                       'GoCamActivityReview',
                       'ParticipantSelector',
                       'ModuleContext',
                       'ModuleConnection',
                       'BiologicalMeaningAssessment',
                       'BiologicalUnit',
                       'RuleConditionSet',
                       'RuleAnnotationAssessment',
                       'CuratedRule',
                       'CuratedRuleConditionSet',
                       'CuratedRuleCondition',
                       'ReplacedAnnotationSource',
                       'CuratedRuleValidationRun',
                       'ParsimonyAssessment',
                       'LiteratureSupportAssessment',
                       'ConditionOverlapAssessment',
                       'GOSpecificityAssessment',
                       'TaxonomicScopeAssessment']} })


class GeneReview(ConfiguredBaseModel):
    """
    Complete review for a gene
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://ai4curation.io/ai-gene-review',
         'slot_usage': {'description': {'name': 'description', 'recommended': True}},
         'tree_root': True})

    id: str = Field(default=..., json_schema_extra = { "linkml_meta": {'domain_of': ['GeneReview',
                       'AlternativeRecord',
                       'AlternativeProduct',
                       'FunctionalIsoform',
                       'Term',
                       'Reference',
                       'ComplexUnit',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModelScenario',
                       'ModuleNode',
                       'ModuleVariantSet',
                       'ModuleAnnoton',
                       'RuleReview',
                       'CuratedRule',
                       'RuleReviewEntry',
                       'PredictionReview']} })
    gene_symbol: str = Field(default=..., description="""Symbol of the gene""", json_schema_extra = { "linkml_meta": {'domain_of': ['GeneReview', 'PredictionReview']} })
    product_type: Optional[ProductTypeEnum] = Field(default=None, description="""Type of gene product (protein, ncRNA, etc.)""", json_schema_extra = { "linkml_meta": {'comments': ['currently not required, assumed PROTEIN by default, but this '
                      'may be explicit in future'],
         'domain_of': ['GeneReview']} })
    aliases: Optional[list[str]] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['GeneReview']} })
    tags: Optional[list[str]] = Field(default=None, description="""Tags associated with the gene for categorization and organization""", json_schema_extra = { "linkml_meta": {'domain_of': ['GeneReview']} })
    status: Optional[GeneReviewStatusEnum] = Field(default=None, description="""Overall status of the gene review""", json_schema_extra = { "linkml_meta": {'domain_of': ['FullTextRequest',
                       'GeneReview',
                       'ReferenceProteomeAssessment',
                       'GeneModelIssue',
                       'ModuleReview',
                       'Conformance',
                       'GoCamReview',
                       'KnowledgeGap',
                       'RuleReview',
                       'CuratedRule',
                       'PredictionReview'],
         'recommended': True} })
    description: Optional[str] = Field(default=None, description="""Description of the entity""", json_schema_extra = { "linkml_meta": {'domain_of': ['GeneReview',
                       'AlternativeRecordEvidence',
                       'AlternativeProduct',
                       'GeneModelIssue',
                       'GeneModelComponent',
                       'FunctionalIsoform',
                       'Term',
                       'Descriptor',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModelScenario',
                       'ModuleNode',
                       'GoCamAssociation',
                       'GoCamReview',
                       'ParticipantSelector',
                       'ModuleConnection',
                       'CoreFunction',
                       'Experiment',
                       'RuleReview',
                       'CuratedRule',
                       'PredictionReview'],
         'recommended': True,
         'slot_uri': 'dcterms:description'} })
    taxon: Term = Field(default=..., description="""The NCBI Taxonomy term for the organism. The id must be a real NCBITaxon id and the label must be its NCBITaxon label, verbatim (term validation checks both via the NCBITaxonEnum binding).""", json_schema_extra = { "linkml_meta": {'bindings': [{'binds_value_of': 'id',
                       'obligation_level': 'REQUIRED',
                       'range': 'NCBITaxonEnum'}],
         'domain_of': ['GeneReview',
                       'GoCamReview',
                       'ParticipantSelector',
                       'PredictionReview']} })
    alternative_products: Optional[list[AlternativeProduct]] = Field(default=None, description="""Alternative splicing products (isoforms) of the gene. Seeded from UniProt ALTERNATIVE PRODUCTS section. Only populated if there are multiple isoforms. Use this to document isoform-specific functions and biology. DEPRECATED: Use functional_isoforms instead for curated functional classes.""", json_schema_extra = { "linkml_meta": {'domain_of': ['GeneReview']} })
    functional_isoforms: Optional[list[FunctionalIsoform]] = Field(default=None, description="""Curated functional isoform classes for the gene. Unlike alternative_products (which is seeded from UniProt), this field is purely curator/agent-defined to capture FUNCTIONALLY RELEVANT distinctions. Examples: - Splice classes that group multiple UniProt isoforms (e.g., WT1 +KTS vs -KTS) - Cleavage products from polyproteins (e.g., POMC peptides) - Modification states with distinct functions Only populate when there ARE functionally distinct forms worth documenting.""", json_schema_extra = { "linkml_meta": {'domain_of': ['GeneReview']} })
    gene_model_issues: Optional[list[GeneModelIssue]] = Field(default=None, description="""Problems with the predicted gene model behind this entry: the protein sequence does not correspond to a single real gene product, for example because two neighbouring genes were joined (fused), one gene was split, or the model is truncated or starts at the wrong codon. Record these when they change how the entry's name, sequence features or annotations should be read. A genuine biological fusion (a real chimeric gene or polyprotein) is not a gene model issue. An entry UniProt already flags as a fragment (DE Flags: Fragment) needs an entry here only when the review finds more than the flag records. See projects/GENE_MODEL_ERRORS.md.""", json_schema_extra = { "linkml_meta": {'domain_of': ['GeneReview']} })
    alternative_records: Optional[list[AlternativeRecord]] = Field(default=None, description="""Manually assessed relationships to alternative UniProt records. The review's primary id remains the preferred accession, normally Swiss-Prot. These are evidence-backed cross-record judgments, not aliases, automatic annotation transfers, or replacements for the primary record.""", json_schema_extra = { "linkml_meta": {'domain_of': ['GeneReview']} })
    reference_proteome_assessments: Optional[list[ReferenceProteomeAssessment]] = Field(default=None, description="""Manual assessments of searched reference proteomes when no supported counterpart was identified. Records the evidence and scope without inventing an alternative accession. A negative search is not proof of gene absence.""", json_schema_extra = { "linkml_meta": {'domain_of': ['GeneReview']} })
    references: Optional[list[Reference]] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['GeneReview',
                       'ModuleReview',
                       'GoCamReview',
                       'RuleReview',
                       'CuratedRule',
                       'PredictionReview']} })
    existing_annotations: Optional[list[ExistingAnnotation]] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['GeneReview']} })
    core_functions: Optional[list[CoreFunction]] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['GeneReview']} })
    proposed_new_terms: Optional[list[ProposedOntologyTerm]] = Field(default=None, description="""Proposed new ontology terms that should exist but don't. Gene reviews and modules both carry this list. Record a new-term request here rather than only in prose (notes, reasons), so that it can be exported.""", json_schema_extra = { "linkml_meta": {'domain_of': ['GeneReview', 'ModuleReview']} })
    proposed_ontology_changes: Optional[list[ProposedOntologyChange]] = Field(default=None, description="""Proposed changes to ontology terms that already exist - obsoletion, merge, definition or label fix, reparenting, mapping removal. The counterpart of `proposed_new_terms`, which covers only creation. Use this rather than prose when a review concludes that a term itself is wrong, and keep it distinct from `source_defects`, which fix an annotation record that used the wrong term.""", json_schema_extra = { "linkml_meta": {'domain_of': ['GeneReview', 'ModuleReview']} })
    suggested_questions: Optional[list[Question]] = Field(default=None, description="""Suggested questions to ask experts about the gene. Only include if not obvious from the literature.""", json_schema_extra = { "linkml_meta": {'domain_of': ['GeneReview'], 'recommended': True} })
    suggested_experiments: Optional[list[Experiment]] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['GeneReview'], 'recommended': True} })
    knowledge_gaps: Optional[list[KnowledgeGap]] = Field(default=None, description="""Curated, literature-grounded statements of what is NOT known — applicable at the level of the whole gene, a single existing annotation, a core function, a whole module, or a single module step/node. The inverse of core_functions: everywhere else the schema records what IS known; here it records, with the same evidentiary discipline, what is not. See the Function Knowledge Gaps project (projects/FUNCTION_KNOWLEDGE_GAPS.md).""", json_schema_extra = { "linkml_meta": {'domain_of': ['GeneReview',
                       'ModuleReview',
                       'ModuleNode',
                       'Review',
                       'CoreFunction']} })


class ReferenceProteomeAssessment(ConfiguredBaseModel):
    """
    Evidence-backed assessment of a reference-proteome search without an asserted alternative accession.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://ai4curation.io/ai-gene-review'})

    reference_proteomes: list[str] = Field(default=..., min_length=1, json_schema_extra = { "linkml_meta": {'domain_of': ['ReferenceProteomeAssessment']} })
    status: ReferenceProteomeAssessmentStatusEnum = Field(default=..., json_schema_extra = { "linkml_meta": {'domain_of': ['FullTextRequest',
                       'GeneReview',
                       'ReferenceProteomeAssessment',
                       'GeneModelIssue',
                       'ModuleReview',
                       'Conformance',
                       'GoCamReview',
                       'KnowledgeGap',
                       'RuleReview',
                       'CuratedRule',
                       'PredictionReview']} })
    reviewed_on: date = Field(default=..., json_schema_extra = { "linkml_meta": {'domain_of': ['ReferenceProteomeAssessment', 'AlternativeRecord']} })
    reason: str = Field(default=..., json_schema_extra = { "linkml_meta": {'domain_of': ['FullTextRequest',
                       'ReferenceProteomeAssessment',
                       'AlternativeRecord',
                       'ReferenceReplacement',
                       'Review',
                       'ConsistencyException']} })
    evidence: list[AlternativeRecordEvidence] = Field(default=..., min_length=1, json_schema_extra = { "linkml_meta": {'domain_of': ['ReferenceProteomeAssessment',
                       'AlternativeRecord',
                       'Descriptor',
                       'ComplexUnit',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModelScenario',
                       'ModuleNode',
                       'ModulePart',
                       'ModuleVariantSet',
                       'ModuleAnnoton',
                       'GoCamAssociation',
                       'GoCamActivityReview',
                       'ParticipantSelector',
                       'ModuleContext',
                       'ModuleConnection',
                       'PaintLoss',
                       'BiologicalUnit',
                       'RuleReviewCorrection']} })

    @field_validator('reference_proteomes')
    def pattern_reference_proteomes(cls, v):
        pattern=re.compile(r"^UP[0-9]{9}$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.match(element):
                    err_msg = f"Invalid reference_proteomes format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.match(v):
            err_msg = f"Invalid reference_proteomes format: {v}"
            raise ValueError(err_msg)
        return v


class AlternativeRecord(ConfiguredBaseModel):
    """
    A manually curated relationship between this review's primary UniProt accession and another record. An equivalent reference-proteome record can be useful for mapping while retaining the curated Swiss-Prot accession. Equivalence does not imply an automatic transfer of every GO assertion, nor that identical sequences alone establish a unique genomic locus.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://ai4curation.io/ai-gene-review'})

    id: str = Field(default=..., description="""Alternative primary UniProt accession, without a prefix.""", json_schema_extra = { "linkml_meta": {'domain_of': ['GeneReview',
                       'AlternativeRecord',
                       'AlternativeProduct',
                       'FunctionalIsoform',
                       'Term',
                       'Reference',
                       'ComplexUnit',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModelScenario',
                       'ModuleNode',
                       'ModuleVariantSet',
                       'ModuleAnnoton',
                       'RuleReview',
                       'CuratedRule',
                       'RuleReviewEntry',
                       'PredictionReview']} })
    relationship: AlternativeRecordRelationshipEnum = Field(default=..., json_schema_extra = { "linkml_meta": {'domain_of': ['AlternativeRecord', 'RelatedEntry']} })
    reference_proteome: str = Field(default=..., description="""Reference proteome containing the alternative record.""", json_schema_extra = { "linkml_meta": {'domain_of': ['AlternativeRecord']} })
    reviewed_on: date = Field(default=..., description="""Date the curator assessed this relationship and its evidence.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ReferenceProteomeAssessment', 'AlternativeRecord']} })
    reason: str = Field(default=..., description="""Curator's rationale for the relationship, including unresolved questions or qualifications about locus identity, cultivar, or annotation differences.""", json_schema_extra = { "linkml_meta": {'domain_of': ['FullTextRequest',
                       'ReferenceProteomeAssessment',
                       'AlternativeRecord',
                       'ReferenceReplacement',
                       'Review',
                       'ConsistencyException']} })
    evidence: list[AlternativeRecordEvidence] = Field(default=..., description="""Typed, cited evidence. Reference-proteome relationships require membership evidence and sequence-comparison or locus-mapping evidence. Record history and qualitative context alone do not establish equivalence.""", min_length=1, json_schema_extra = { "linkml_meta": {'domain_of': ['ReferenceProteomeAssessment',
                       'AlternativeRecord',
                       'Descriptor',
                       'ComplexUnit',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModelScenario',
                       'ModuleNode',
                       'ModulePart',
                       'ModuleVariantSet',
                       'ModuleAnnoton',
                       'GoCamAssociation',
                       'GoCamActivityReview',
                       'ParticipantSelector',
                       'ModuleContext',
                       'ModuleConnection',
                       'PaintLoss',
                       'BiologicalUnit',
                       'RuleReviewCorrection']} })

    @field_validator('id')
    def pattern_id(cls, v):
        pattern=re.compile(r"^([OPQ][0-9][A-Z0-9]{3}[0-9]|[A-NR-Z][0-9]([A-Z][A-Z0-9]{2}[0-9]){1,2})$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.match(element):
                    err_msg = f"Invalid id format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.match(v):
            err_msg = f"Invalid id format: {v}"
            raise ValueError(err_msg)
        return v

    @field_validator('reference_proteome')
    def pattern_reference_proteome(cls, v):
        pattern=re.compile(r"^UP[0-9]{9}$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.match(element):
                    err_msg = f"Invalid reference_proteome format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.match(v):
            err_msg = f"Invalid reference_proteome format: {v}"
            raise ValueError(err_msg)
        return v


class AlternativeRecordEvidence(ConfiguredBaseModel):
    """
    One evidence claim for a manually assessed cross-record relationship. Keep reviewer interpretation in description and verbatim source quotations in supported_by. Cite dated database snapshots for reproducibility; UniSave entry versions establish record history, not sequence equivalence by themselves.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://ai4curation.io/ai-gene-review',
         'slot_usage': {'description': {'name': 'description', 'required': True},
                        'supported_by': {'minimum_cardinality': 1,
                                         'name': 'supported_by',
                                         'required': True}}})

    description: str = Field(default=..., description="""Description of the entity""", json_schema_extra = { "linkml_meta": {'domain_of': ['GeneReview',
                       'AlternativeRecordEvidence',
                       'AlternativeProduct',
                       'GeneModelIssue',
                       'GeneModelComponent',
                       'FunctionalIsoform',
                       'Term',
                       'Descriptor',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModelScenario',
                       'ModuleNode',
                       'GoCamAssociation',
                       'GoCamReview',
                       'ParticipantSelector',
                       'ModuleConnection',
                       'CoreFunction',
                       'Experiment',
                       'RuleReview',
                       'CuratedRule',
                       'PredictionReview'],
         'slot_uri': 'dcterms:description'} })
    supported_by: list[SupportingTextInReference] = Field(default=..., min_length=1, json_schema_extra = { "linkml_meta": {'domain_of': ['AlternativeRecordEvidence',
                       'GeneModelIssue',
                       'ProposedOntologyChange',
                       'SourceDefect',
                       'FindingReview',
                       'Review',
                       'CoreFunction',
                       'ProposedOntologyTerm',
                       'RuleReview',
                       'RuleReviewCorrection',
                       'RuleAnnotationAssessment',
                       'CuratedRule',
                       'ParsimonyAssessment',
                       'LiteratureSupportAssessment',
                       'ConditionOverlapAssessment',
                       'GOSpecificityAssessment',
                       'TaxonomicScopeAssessment',
                       'PredictionAssessment'],
         'recommended': True} })
    type: AlternativeRecordEvidenceTypeEnum = Field(default=..., json_schema_extra = { "linkml_meta": {'domain_of': ['AlternativeRecordEvidence',
                       'FunctionalIsoform',
                       'FunctionalIsoformMapping',
                       'RuleReviewEntry']} })


class AlternativeProduct(ConfiguredBaseModel):
    """
    An alternative splicing product (isoform) of the gene. Corresponds to UniProt isoform entries. Use this to document isoform-specific functions where different isoforms have distinct or even antagonistic biological activities. DEPRECATED: Use FunctionalIsoform instead for curated functional classes.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://ai4curation.io/ai-gene-review',
         'slot_usage': {'description': {'description': 'Agent-populated description of '
                                                       "the isoform's function. "
                                                       'Document any isoform-specific '
                                                       'functions, expression '
                                                       'patterns, or biological '
                                                       'activities that differ from '
                                                       'other isoforms.',
                                        'name': 'description',
                                        'recommended': True},
                        'id': {'description': 'UniProt isoform ID (e.g., Q07817-1, '
                                              'Q07817-2)',
                               'name': 'id',
                               'required': True},
                        'name': {'description': 'Common name of the isoform (e.g., '
                                                'Bcl-xL, Bcl-xS)',
                                 'name': 'name',
                                 'required': False},
                        'sequence_note': {'description': 'Brief note about sequence '
                                                         'differences (e.g., "lacks '
                                                         'exon 2", "shorter '
                                                         'C-terminus")',
                                          'name': 'sequence_note',
                                          'required': False}}})

    id: str = Field(default=..., description="""UniProt isoform ID (e.g., Q07817-1, Q07817-2)""", json_schema_extra = { "linkml_meta": {'domain_of': ['GeneReview',
                       'AlternativeRecord',
                       'AlternativeProduct',
                       'FunctionalIsoform',
                       'Term',
                       'Reference',
                       'ComplexUnit',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModelScenario',
                       'ModuleNode',
                       'ModuleVariantSet',
                       'ModuleAnnoton',
                       'RuleReview',
                       'CuratedRule',
                       'RuleReviewEntry',
                       'PredictionReview']} })
    name: Optional[str] = Field(default=None, description="""Common name of the isoform (e.g., Bcl-xL, Bcl-xS)""", json_schema_extra = { "linkml_meta": {'domain_of': ['AlternativeProduct', 'FunctionalIsoform', 'BiologicalUnit']} })
    sequence_note: Optional[str] = Field(default=None, description="""Brief note about sequence differences (e.g., \"lacks exon 2\", \"shorter C-terminus\")""", json_schema_extra = { "linkml_meta": {'domain_of': ['AlternativeProduct']} })
    description: Optional[str] = Field(default=None, description="""Agent-populated description of the isoform's function. Document any isoform-specific functions, expression patterns, or biological activities that differ from other isoforms.""", json_schema_extra = { "linkml_meta": {'domain_of': ['GeneReview',
                       'AlternativeRecordEvidence',
                       'AlternativeProduct',
                       'GeneModelIssue',
                       'GeneModelComponent',
                       'FunctionalIsoform',
                       'Term',
                       'Descriptor',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModelScenario',
                       'ModuleNode',
                       'GoCamAssociation',
                       'GoCamReview',
                       'ParticipantSelector',
                       'ModuleConnection',
                       'CoreFunction',
                       'Experiment',
                       'RuleReview',
                       'CuratedRule',
                       'PredictionReview'],
         'recommended': True,
         'slot_uri': 'dcterms:description'} })


class GeneModelIssue(ConfiguredBaseModel):
    """
    A problem with the predicted gene model of the reviewed entry, with the evidence for it. For a fused model, list each underlying gene as a component and give the segment of the entry that the review's functional statements apply to.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://ai4curation.io/ai-gene-review'})

    supported_by: Optional[list[SupportingTextInReference]] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['AlternativeRecordEvidence',
                       'GeneModelIssue',
                       'ProposedOntologyChange',
                       'SourceDefect',
                       'FindingReview',
                       'Review',
                       'CoreFunction',
                       'ProposedOntologyTerm',
                       'RuleReview',
                       'RuleReviewCorrection',
                       'RuleAnnotationAssessment',
                       'CuratedRule',
                       'ParsimonyAssessment',
                       'LiteratureSupportAssessment',
                       'ConditionOverlapAssessment',
                       'GOSpecificityAssessment',
                       'TaxonomicScopeAssessment',
                       'PredictionAssessment'],
         'recommended': True} })
    issue_type: GeneModelIssueTypeEnum = Field(default=..., json_schema_extra = { "linkml_meta": {'domain_of': ['GeneModelIssue']} })
    status: GeneModelIssueStatusEnum = Field(default=..., description="""How well established the problem is.""", json_schema_extra = { "linkml_meta": {'domain_of': ['FullTextRequest',
                       'GeneReview',
                       'ReferenceProteomeAssessment',
                       'GeneModelIssue',
                       'ModuleReview',
                       'Conformance',
                       'GoCamReview',
                       'KnowledgeGap',
                       'RuleReview',
                       'CuratedRule',
                       'PredictionReview']} })
    description: str = Field(default=..., description="""What is wrong with the model and what it does to the entry's name and annotations (e.g. \"named after the Nup85-like half; the carboxylase half carries the phenotype\").""", json_schema_extra = { "linkml_meta": {'domain_of': ['GeneReview',
                       'AlternativeRecordEvidence',
                       'AlternativeProduct',
                       'GeneModelIssue',
                       'GeneModelComponent',
                       'FunctionalIsoform',
                       'Term',
                       'Descriptor',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModelScenario',
                       'ModuleNode',
                       'GoCamAssociation',
                       'GoCamReview',
                       'ParticipantSelector',
                       'ModuleConnection',
                       'CoreFunction',
                       'Experiment',
                       'RuleReview',
                       'CuratedRule',
                       'PredictionReview']} })
    components: Optional[list[GeneModelComponent]] = Field(default=None, description="""For fused (or split) models: the separate genes or proteins that make up the entry, each with the segment of the entry it covers.""", json_schema_extra = { "linkml_meta": {'domain_of': ['GeneModelIssue']} })
    reviewed_segment: Optional[str] = Field(default=None, description="""Residue range of this entry (start-end, 1-based) that the review's functional statements refer to, when only part of a fused or extended model is the gene product being reviewed.""", json_schema_extra = { "linkml_meta": {'domain_of': ['GeneModelIssue']} })
    evidence_types: Optional[list[GeneModelEvidenceEnum]] = Field(default=None, description="""Kinds of evidence for the issue.""", json_schema_extra = { "linkml_meta": {'domain_of': ['GeneModelIssue']} })

    @field_validator('reviewed_segment')
    def pattern_reviewed_segment(cls, v):
        pattern=re.compile(r"^[0-9]+-[0-9]+$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.match(element):
                    err_msg = f"Invalid reviewed_segment format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.match(v):
            err_msg = f"Invalid reviewed_segment format: {v}"
            raise ValueError(err_msg)
        return v


class GeneModelComponent(ConfiguredBaseModel):
    """
    One underlying gene or protein of a fused (or split) gene model, identified in an independent annotation or assembly, with the segment of the reviewed entry it corresponds to.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://ai4curation.io/ai-gene-review'})

    accession: Optional[str] = Field(default=None, description="""Identifier of the separate protein or gene in the other annotation, as a UniProtKB or UniParc accession or a locus tag (e.g. A0A2T0ACW0, RTO4_12867).""", json_schema_extra = { "linkml_meta": {'domain_of': ['GeneModelComponent', 'ResiduePosition']} })
    segment: Optional[str] = Field(default=None, description="""Residue range of the reviewed entry covered by this component (start-end, 1-based).""", json_schema_extra = { "linkml_meta": {'domain_of': ['GeneModelComponent']} })
    description: Optional[str] = Field(default=None, description="""What this component is (e.g. \"3-methylcrotonyl-CoA carboxylase biotin carboxylase subunit; carries the leucine-specific fitness defect\").""", json_schema_extra = { "linkml_meta": {'domain_of': ['GeneReview',
                       'AlternativeRecordEvidence',
                       'AlternativeProduct',
                       'GeneModelIssue',
                       'GeneModelComponent',
                       'FunctionalIsoform',
                       'Term',
                       'Descriptor',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModelScenario',
                       'ModuleNode',
                       'GoCamAssociation',
                       'GoCamReview',
                       'ParticipantSelector',
                       'ModuleConnection',
                       'CoreFunction',
                       'Experiment',
                       'RuleReview',
                       'CuratedRule',
                       'PredictionReview']} })

    @field_validator('segment')
    def pattern_segment(cls, v):
        pattern=re.compile(r"^[0-9]+-[0-9]+$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.match(element):
                    err_msg = f"Invalid segment format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.match(v):
            err_msg = f"Invalid segment format: {v}"
            raise ValueError(err_msg)
        return v


class FunctionalIsoform(ConfiguredBaseModel):
    """
    A curated functional isoform class. Unlike AlternativeProduct (which maps 1:1 to UniProt isoforms), this captures FUNCTIONALLY RELEVANT distinctions that may: - Group multiple UniProt isoforms into a functional class (e.g., WT1 +KTS isoforms) - Represent cleavage products from polyproteins (e.g., POMC peptides) - Describe modification states or conformational variants Only create entries when there ARE functionally distinct forms worth documenting.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://ai4curation.io/ai-gene-review'})

    id: str = Field(default=..., description="""Curator-defined identifier for this functional class. Use a descriptive format like GENE_CLASS (e.g., WT1_PLUS_KTS, POMC_ACTH, BCL2L1_XL).""", json_schema_extra = { "linkml_meta": {'domain_of': ['GeneReview',
                       'AlternativeRecord',
                       'AlternativeProduct',
                       'FunctionalIsoform',
                       'Term',
                       'Reference',
                       'ComplexUnit',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModelScenario',
                       'ModuleNode',
                       'ModuleVariantSet',
                       'ModuleAnnoton',
                       'RuleReview',
                       'CuratedRule',
                       'RuleReviewEntry',
                       'PredictionReview']} })
    name: str = Field(default=..., description="""Human-readable name for this functional class (e.g., \"+KTS isoforms\", \"ACTH/Corticotropin\", \"Bcl-xL\").""", json_schema_extra = { "linkml_meta": {'domain_of': ['AlternativeProduct', 'FunctionalIsoform', 'BiologicalUnit']} })
    type: FunctionalIsoformTypeEnum = Field(default=..., description="""Type of functional distinction (SPLICE_VARIANT, SPLICE_CLASS, CLEAVAGE_PRODUCT, MODIFICATION_STATE, CONFORMATIONAL_STATE).""", json_schema_extra = { "linkml_meta": {'domain_of': ['AlternativeRecordEvidence',
                       'FunctionalIsoform',
                       'FunctionalIsoformMapping',
                       'RuleReviewEntry']} })
    maps_to: Optional[list[FunctionalIsoformMapping]] = Field(default=None, description="""Mappings to underlying UniProt identifiers. Optional - some functional classes may not map cleanly to specific UniProt IDs.""", json_schema_extra = { "linkml_meta": {'domain_of': ['FunctionalIsoform']} })
    description: str = Field(default=..., description="""Detailed description of this functional class. Document the specific functions, how they differ from other classes, tissue specificity, and any antagonistic relationships (e.g., \"OREXIGENIC - opposite to alpha-MSH\").""", json_schema_extra = { "linkml_meta": {'domain_of': ['GeneReview',
                       'AlternativeRecordEvidence',
                       'AlternativeProduct',
                       'GeneModelIssue',
                       'GeneModelComponent',
                       'FunctionalIsoform',
                       'Term',
                       'Descriptor',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModelScenario',
                       'ModuleNode',
                       'GoCamAssociation',
                       'GoCamReview',
                       'ParticipantSelector',
                       'ModuleConnection',
                       'CoreFunction',
                       'Experiment',
                       'RuleReview',
                       'CuratedRule',
                       'PredictionReview']} })
    isoform_specific_terms: Optional[list[Term]] = Field(default=None, description="""GO terms that are specific to this functional class. These are terms that should NOT be annotated to the gene as a whole, only to this specific form. Using Term objects enables linkml-term-validator checking.""", json_schema_extra = { "linkml_meta": {'domain_of': ['FunctionalIsoform']} })
    source_defects: Optional[list[SourceDefect]] = Field(default=None, description="""Defects in UniProt's (or another source's) record of this isoform, for example an isoform established in the literature that the reviewed UniProt entry does not list (defect_type MISSING_ISOFORM). See docs/source_defects.md.""", json_schema_extra = { "linkml_meta": {'domain_of': ['FunctionalIsoform',
                       'ReferenceReview',
                       'GoCamActivityReview',
                       'Review',
                       'RuleReview']} })


class FunctionalIsoformMapping(ConfiguredBaseModel):
    """
    A mapping from a functional isoform class to underlying UniProt identifiers. Allows grouping multiple UniProt isoforms or chains into a single functional class.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://ai4curation.io/ai-gene-review'})

    type: FunctionalIsoformMappingTypeEnum = Field(default=..., description="""Type of identifier (UNIPROT_ISOFORM, UNIPROT_CHAIN, REFSEQ_PROTEIN or UNIPROTKB_UNREVIEWED)""", json_schema_extra = { "linkml_meta": {'domain_of': ['AlternativeRecordEvidence',
                       'FunctionalIsoform',
                       'FunctionalIsoformMapping',
                       'RuleReviewEntry']} })
    ids: list[str] = Field(default=..., description="""UniProt identifiers belonging to this functional class. For UNIPROT_ISOFORM: P19544-1, P19544-2, etc. For UNIPROT_CHAIN: PRO_0000024969, PRO_0000024970, etc. For REFSEQ_PROTEIN: NP_001123538.1 (versioned RefSeq protein). For UNIPROTKB_UNREVIEWED: B7ZCA0 (a TrEMBL accession).""", json_schema_extra = { "linkml_meta": {'domain_of': ['FunctionalIsoformMapping']} })
    residues: Optional[str] = Field(default=None, description="""Residue range for cleavage products (e.g., \"138-176\" for ACTH). Only applicable for UNIPROT_CHAIN type.""", json_schema_extra = { "linkml_meta": {'domain_of': ['FunctionalIsoformMapping']} })


class Term(ConfiguredBaseModel):
    """
    A term in a specific ontology
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://ai4curation.io/ai-gene-review',
         'slot_usage': {'id': {'description': 'A CURIE for a term or database object '
                                              'in GO, CL, CHEBI, UniProtKB, PANTHER, '
                                              'etc.',
                               'name': 'id'},
                        'label': {'description': 'the term name',
                                  'name': 'label',
                                  'required': True}}})

    id: str = Field(default=..., description="""A CURIE for a term or database object in GO, CL, CHEBI, UniProtKB, PANTHER, etc.""", json_schema_extra = { "linkml_meta": {'domain_of': ['GeneReview',
                       'AlternativeRecord',
                       'AlternativeProduct',
                       'FunctionalIsoform',
                       'Term',
                       'Reference',
                       'ComplexUnit',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModelScenario',
                       'ModuleNode',
                       'ModuleVariantSet',
                       'ModuleAnnoton',
                       'RuleReview',
                       'CuratedRule',
                       'RuleReviewEntry',
                       'PredictionReview']} })
    label: str = Field(default=..., description="""the term name""", json_schema_extra = { "linkml_meta": {'domain_of': ['Term',
                       'ComplexUnit',
                       'ModelScenario',
                       'ModuleNode',
                       'ModuleVariantSet',
                       'ModuleAnnoton',
                       'RuleCondition',
                       'RuleAnnotationAssessment',
                       'CuratedRuleCondition',
                       'RuleReviewEntry'],
         'slot_uri': 'rdfs:label'} })
    description: Optional[str] = Field(default=None, description="""Description of the entity""", json_schema_extra = { "linkml_meta": {'domain_of': ['GeneReview',
                       'AlternativeRecordEvidence',
                       'AlternativeProduct',
                       'GeneModelIssue',
                       'GeneModelComponent',
                       'FunctionalIsoform',
                       'Term',
                       'Descriptor',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModelScenario',
                       'ModuleNode',
                       'GoCamAssociation',
                       'GoCamReview',
                       'ParticipantSelector',
                       'ModuleConnection',
                       'CoreFunction',
                       'Experiment',
                       'RuleReview',
                       'CuratedRule',
                       'PredictionReview'],
         'slot_uri': 'dcterms:description'} })
    ontology: Optional[str] = Field(default=None, description="""Ontology of the term. E.g `go`, `cl`, `hp`""", json_schema_extra = { "linkml_meta": {'domain_of': ['Term', 'ProposedOntologyChange']} })


class Reference(ConfiguredBaseModel):
    """
    A reference is a published text  that describes a finding or a method. References might be formal publications (where the ID is a PMID), or for methods, a GO_REF. Additionally, a reference to a local ad-hoc analysis or review can be made by using the `file:` prefix.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://ai4curation.io/ai-gene-review',
         'slot_usage': {'id': {'implements': ['dcterms:references'], 'name': 'id'}}})

    id: str = Field(default=..., json_schema_extra = { "linkml_meta": {'domain_of': ['GeneReview',
                       'AlternativeRecord',
                       'AlternativeProduct',
                       'FunctionalIsoform',
                       'Term',
                       'Reference',
                       'ComplexUnit',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModelScenario',
                       'ModuleNode',
                       'ModuleVariantSet',
                       'ModuleAnnoton',
                       'RuleReview',
                       'CuratedRule',
                       'RuleReviewEntry',
                       'PredictionReview'],
         'implements': ['dcterms:references']} })
    title: str = Field(default=..., description="""Title of the entity""", json_schema_extra = { "linkml_meta": {'domain_of': ['EvidenceItem',
                       'Reference',
                       'ModuleReview',
                       'ExecutableModel',
                       'GoCamAssociation',
                       'GoCamReview',
                       'CuratedRule'],
         'slot_uri': 'dcterms:title'} })
    findings: Optional[list[Finding]] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['Reference'], 'recommended': True} })
    is_invalid: Optional[bool] = Field(default=None, description="""Whether the reference is invalid (e.g., retracted or replaced)""", json_schema_extra = { "linkml_meta": {'domain_of': ['Reference']} })
    publication_type: Optional[PublicationTypeEnum] = Field(default=None, description="""The kind of publication or source this reference is (e.g. primary research article, review, meta-analysis, database record, AI deep-research report). For PMIDs this is normally inferred from the PubMed publication-type ('PT') metadata rather than set by hand; for non-PMID references (GO_REF, Reactome, file:) it is inferred from the identifier. Lets analyses ask, e.g., whether review articles or abstracts alone are sufficient to support a given annotation action.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Reference']} })
    reference_review: Optional[ReferenceReview] = Field(default=None, description="""Manual reviewer assessment of this reference (relevance, and citation correctness / scientific soundness). Reviewer-supplied, distinct from the machine-fetched id/title.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Reference']} })


class ReferenceReview(ConfiguredBaseModel):
    """
    Manual reviewer assessment of a reference - how relevant it is to the gene's function, and whether it is correctly cited and scientifically sound. Distinct from the machine-fetched id/title fields; all fields are optional and reviewer-supplied.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://ai4curation.io/ai-gene-review',
         'slot_usage': {'source_defects': {'description': 'Errors in the cited '
                                                          "source's own curated text "
                                                          '(a MOD gene description '
                                                          'cited as its '
                                                          '-deep-research-<mod>.md '
                                                          'file, or a UniProt FUNCTION '
                                                          'or other comment cited as '
                                                          'the -uniprot.txt file), in '
                                                          'reportable form. Use '
                                                          'WRONG_STATEMENT, '
                                                          'OUTDATED_STATEMENT or '
                                                          'MISSING_STATEMENT. See '
                                                          'docs/source_defects.md, '
                                                          '"Cited source text".',
                                           'name': 'source_defects'}}})

    relevance: Optional[ReferenceRelevanceEnum] = Field(default=None, description="""Reviewer judgment of how relevant the reference is to the gene's function and this review.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ReferenceReview']} })
    correctness: Optional[ReferenceCorrectnessEnum] = Field(default=None, description="""Reviewer's overall assessment of a reference's trustworthiness - both citation correctness (the identifier resolves to the intended paper that supports its use) and scientific soundness of that paper's claim.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ReferenceReview']} })
    review_notes: Optional[str] = Field(default=None, description="""Free-text note explaining the relevance/correctness judgment (e.g. what was verified, or why a citation is wrong, disputed, or low quality).""", json_schema_extra = { "linkml_meta": {'domain_of': ['ReferenceReview', 'ReferenceReplacement', 'FindingReview']} })
    replacement: Optional[ReferenceReplacement] = Field(default=None, description="""Manually established replacement for this reference identifier. This records identifier provenance, not a biological contradiction or retraction, and does not implicitly redirect supporting_text to another publication.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ReferenceReview']} })
    source_defects: Optional[list[SourceDefect]] = Field(default=None, description="""Errors in the cited source's own curated text (a MOD gene description cited as its -deep-research-<mod>.md file, or a UniProt FUNCTION or other comment cited as the -uniprot.txt file), in reportable form. Use WRONG_STATEMENT, OUTDATED_STATEMENT or MISSING_STATEMENT. See docs/source_defects.md, \"Cited source text\".""", json_schema_extra = { "linkml_meta": {'domain_of': ['FunctionalIsoform',
                       'ReferenceReview',
                       'GoCamActivityReview',
                       'Review',
                       'RuleReview']} })


class ReferenceReplacement(ConfiguredBaseModel):
    """
    A curated identifier remapping. Keep the original Reference.id and original_reference_id; declare the target in references and explicitly cite it in supported_by when quoting its text. Record how the mapping was established in review_notes. A duplicate-record deletion is not a retraction of the paper.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://ai4curation.io/ai-gene-review',
         'slot_usage': {'reference_id': {'description': 'The identifier that replaces '
                                                        'the original one.',
                                         'name': 'reference_id'}}})

    reference_id: str = Field(default=..., description="""The identifier that replaces the original one.""", json_schema_extra = { "linkml_meta": {'domain_of': ['SupportingText', 'ReferenceReplacement'],
         'implements': ['dcterms:references']} })
    review_notes: Optional[str] = Field(default=None, description="""Free-text note explaining the relevance/correctness judgment (e.g. what was verified, or why a citation is wrong, disputed, or low quality).""", json_schema_extra = { "linkml_meta": {'domain_of': ['ReferenceReview', 'ReferenceReplacement', 'FindingReview']} })
    reason: ReferenceReplacementReasonEnum = Field(default=..., description="""Why the source identifier should resolve to the target reference.""", json_schema_extra = { "linkml_meta": {'domain_of': ['FullTextRequest',
                       'ReferenceProteomeAssessment',
                       'AlternativeRecord',
                       'ReferenceReplacement',
                       'Review',
                       'ConsistencyException']} })


class ProposedOntologyChange(ConfiguredBaseModel):
    """
    A proposed change to an *existing* ontology term, stated precisely enough that a term-tracker request can be generated from it and, where the change is mechanical, applied with KGCL tooling.
    This is the counterpart of `proposed_new_terms`, which covers only creation. Everything else a review might want to ask of an ontology - obsolete this term, merge these two, fix this definition, move this term under a different parent, drop this mapping - has no other structured home, and has historically been written as prose in a `projects/*.md` page with hand-maintained tables of term ids.
    It is also distinct from `SourceDefect`, which fixes an *annotation record* (a GOA row, a UniProt entry, a GO-CAM activity). A source defect says the annotation used the wrong term; a proposed ontology change says the term itself is wrong. The same review can carry both, and often should: obsoleting a term does not by itself repoint the rows that use it.
    `change_type` names a KGCL (Knowledge Graph Change Language) class, and the structured slots below carry that class's own fields, so an entry can be emitted as KGCL for `oaklib apply` or as its controlled-English DSL. What KGCL does not model is the argument for a change, or which direction it travels in: `justification`, `supported_by`, `confidence`, `origin`, `stance`, `request_status` and `adoption_status` are this repository's additions, and are the point of recording a proposal here rather than only in a tracker. `confidence` reuses `SourceDefectConfidenceEnum`, since grading our own case means the same thing in both places; the lifecycle does not, because a request made of an ontology and the migration it creates for us move independently. There is no `report_status` on this class: that slot belongs to `SourceDefect`.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://ai4curation.io/ai-gene-review'})

    change_type: OntologyChangeTypeEnum = Field(default=..., description="""The kind of change, named after the KGCL class that models it. Each permissible value carries that class's URI as its `meaning`.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ProposedOntologyChange']} })
    ontology: str = Field(default=..., description="""Prefix of the ontology that owns the term and would make the change (GO, UBERON, CL, CHEBI, PR, SO). Free text rather than an enum because a review may touch an ontology no enum here anticipated.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Term', 'ProposedOntologyChange']} })
    about_node: Term = Field(default=..., description="""The existing term the change is about, with its current label copied from the ontology. For a merge this is the term that would be obsoleted, not the one that survives.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ProposedOntologyChange']} })
    change_dsl: Optional[str] = Field(default=None, description="""The change in KGCL's controlled-English DSL, e.g. `obsolete GO:0099022 with replacement GO:7770062`. Redundant with the structured slots by design: it is what a curator reads and what round-trips through KGCL's parser, so a mismatch between the two is a detectable error rather than a silent one.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ProposedOntologyChange']} })
    has_direct_replacement: Optional[Term] = Field(default=None, description="""The term that replaces `about_node` outright, where one exists (KGCL `has_direct_replacement`; becomes `term replaced by`). Annotations on the obsoleted term can be repointed here mechanically.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ProposedOntologyChange']} })
    has_nondirect_replacement: Optional[list[Term]] = Field(default=None, description="""Terms offered as alternatives without being equivalent (KGCL `has_nondirect_replacement`; becomes `consider`). A curator must choose per annotation, so these are advice and never a mechanical repoint. More than one is normal, and is the usual case when a term is obsoleted because it conflated two things.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ProposedOntologyChange']} })
    old_value: Optional[str] = Field(default=None, description="""The current value being changed, in one of three ways.
For a change that replaces a value rather than a term, it is the existing definition text, label, or synonym, copied from the ontology verbatim.
For the three reparenting changes (`NODE_MOVE`, `NODE_DEEPENING`, `NODE_SHALLOWING`) it holds the CURIE of the current parent, because that is what KGCL's `from` clause takes, while `subject` holds the new parent.
For `REMOVE_MAPPING` it identifies the mapping being withdrawn, as the `PREFIX:ID` of the source that carries it (`InterPro:IPR007225`, `UniRule:UR000459766`). Note this is the mapping's subject and not its predicate, and it comes from the mapping file rather than from the ontology: a mapping removal is a request made of InterPro2GO or UniRule, not of GO. It is the only field saying which mapping, and `just export-ontology-changes` renders it as the request's \"Mapping to remove\"; the policy module requires it for this change type.
`MAPPING_PREDICATE_CHANGE` is the exception to that: there, `old_value` and `new_value` are the mapping's current and proposed *predicate*, which is what the change is about, so they behave like the other value changes. Which mapping is being repredicated has no slot of its own, and `about_node` names only the GO term involved — a real gap, recorded rather than papered over, and the reason no committed record uses this change type yet.
The slot stays a plain string across all three, so a CURIE here is shape-checked by the policy module rather than resolved as a `Term`.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ProposedOntologyChange']} })
    new_value: Optional[str] = Field(default=None, description="""The proposed replacement for `old_value`, in the same terms: the new definition text, label or synonym, the new parent's CURIE for a reparenting change, or the new predicate for a `MAPPING_PREDICATE_CHANGE`. A `REMOVE_MAPPING` withdraws a mapping rather than replacing it, so it leaves this unset.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ProposedOntologyChange']} })
    subject: Optional[Term] = Field(default=None, description="""For an edge change (`EDGE_CREATION`, `EDGE_DELETION`, `NODE_MOVE`, `NODE_DEEPENING`, `NODE_SHALLOWING`), the other end of the edge: the parent to add, remove, or move under. `about_node` stays the term the change is about.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ProposedOntologyChange']} })
    predicate: Optional[str] = Field(default=None, description="""For an edge change, the relation as a CURIE (`rdfs:subClassOf`, `BFO:0000050` part_of, `RO:0002211` regulates). Needed because moving a term under a new parent and adding a `part_of` link to it are different changes.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ProposedOntologyChange',
                       'ModuleConnection',
                       'AnnotationExtension',
                       'TermMapping']} })
    origin: OntologyChangeOriginEnum = Field(default=..., description="""Who wants this change: this repository, or the ontology itself. The two carry different work and different risks, and conflating them produces records that assert things nobody did. A change we propose needs a ticket filed and chased; a change the ontology has proposed or already made needs our own affected content migrated, and the risk is that we never notice it landed.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ProposedOntologyChange']} })
    stance: Optional[OntologyChangeStanceEnum] = Field(default=None, description="""Our position on a change we did not originate. Only meaningful when `origin` is one of the upstream values; a change we proposed needs no stance, since proposing it is the position. This is what makes \"upstream plans to do this and we think it is wrong\" expressible at all.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ProposedOntologyChange']} })
    justification: str = Field(default=..., description="""For a change we propose, why the ontology should make it, self-contained enough to paste into a term tracker: state what is wrong with the current term, not merely what this repository would prefer. For a change we did not originate, what the upstream rationale is and - where `stance` is not plain agreement - what we think of it.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ProposedOntologyChange', 'ProposedOntologyTerm']} })
    confidence: Optional[SourceDefectConfidenceEnum] = Field(default=None, description="""How firmly the case for the change is established. Required for a `SELF_PROPOSED` change, where it grades our own argument, and left unset otherwise: on an upstream change the ontology's own decision is not ours to grade, and what a curator has actually verified belongs in `ontology_state_verified`. Reuses the source-defect enum deliberately, since the three levels mean the same thing and a parallel enum would drift from it.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ProposedOntologyChange', 'SourceDefect', 'RuleReview']} })
    affected_annotations: Optional[list[str]] = Field(default=None, description="""Paths or term references in this repository that depend on the term and would need revisiting if the change landed, e.g. `genes/human/TMF1/TMF1-ai-review.yaml`. What makes a proposal actionable rather than abstract, and what the obsoletion project pages currently track as hand-maintained markdown tables.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ProposedOntologyChange']} })
    supported_by: Optional[list[SupportingTextInReference]] = Field(default=None, description="""Verbatim evidence for the change, held to the same exact-quote standard as any other supporting text. An obsoletion argued from nothing but a reviewer's judgement should say so by carrying no quotes, rather than by paraphrasing a source.""", json_schema_extra = { "linkml_meta": {'domain_of': ['AlternativeRecordEvidence',
                       'GeneModelIssue',
                       'ProposedOntologyChange',
                       'SourceDefect',
                       'FindingReview',
                       'Review',
                       'CoreFunction',
                       'ProposedOntologyTerm',
                       'RuleReview',
                       'RuleReviewCorrection',
                       'RuleAnnotationAssessment',
                       'CuratedRule',
                       'ParsimonyAssessment',
                       'LiteratureSupportAssessment',
                       'ConditionOverlapAssessment',
                       'GOSpecificityAssessment',
                       'TaxonomicScopeAssessment',
                       'PredictionAssessment']} })
    request_status: Optional[OntologyChangeRequestStatusEnum] = Field(default=None, description="""How far *our* request has got with the ontology. Only meaningful for a `SELF_PROPOSED` change: on an upstream change we filed nothing, and the old spelling of this slot made such a record claim that the ontology had acted on a report that never existed.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ProposedOntologyChange']} })
    adoption_status: Optional[OntologyChangeAdoptionStatusEnum] = Field(default=None, description="""How far *we* have got migrating our own content to match, once the change has landed or is certain to. This is the half of the work that an upstream-originated change creates, and the half that silently does not happen: a landed obsoletion whose `affected_annotations` are still unmigrated leaves this repository citing obsolete terms.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ProposedOntologyChange']} })
    ontology_state_verified: Optional[date] = Field(default=None, description="""When a curator last checked the term's actual state in the ontology, rather than restating a plan. Both obsoletion projects backfilled here had audits that said a term was live after it had been retired, so an undated status is not evidence of anything. Record the date of the lookup, not of the plan.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ProposedOntologyChange']} })
    upstream_tracker_issue: Optional[str] = Field(default=None, description="""The ontology's own tracker issue for this change, whoever opened it (KGCL `term_tracker_issue`). For GO this is a geneontology/go-ontology or go-annotation issue. Deliberately not named \"ours\": the same slot carries a ticket we filed and one we are reacting to, and `origin` says which.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ProposedOntologyChange']} })
    pull_request: Optional[str] = Field(default=None, description="""The pull request implementing the change, once opened (KGCL `pull_request`).""", json_schema_extra = { "linkml_meta": {'domain_of': ['ProposedOntologyChange']} })
    see_also: Optional[list[str]] = Field(default=None, description="""Related material: a `projects/*.md` page carrying the full argument, a prior tracker discussion, an upstream design document.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ProposedOntologyChange']} })


class SourceDefect(ConfiguredBaseModel):
    """
    A defect in a source database record (a GOA/MOD annotation row, a UniProt entry, a GO-CAM activity, an interaction record), stated precisely enough that a report to the responsible resource can be generated from it. It records what the source asserts, what it should assert where that is known, why, and how sure the reviewer is. It does not replace the review action: the action says what this repository does with the claim; the source defect says what the source should fix.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://ai4curation.io/ai-gene-review'})

    defect_type: SourceDefectTypeEnum = Field(default=..., description="""What is wrong with the source record.""", json_schema_extra = { "linkml_meta": {'domain_of': ['SourceDefect']} })
    resource: SourceResourceEnum = Field(default=..., description="""The resource that holds the defective record and would need to fix it (for a GOA row, the assigned_by group, not the GOA aggregator).""", json_schema_extra = { "linkml_meta": {'domain_of': ['SourceDefect']} })
    record: Optional[str] = Field(default=None, description="""Identifier of the defective record where one exists, e.g. a GO-CAM activity id (gomodel:.../...), a UniProt accession, or an IntAct interaction id. Leave unset when the defective record is the enclosing annotation itself, as it is for most GOA rows. Set it when the defective record is a different one, most often the donor of a propagated row: then requested_change describes what should happen to that record, not to the enclosing row, which follows from it.""", json_schema_extra = { "linkml_meta": {'domain_of': ['SourceDefect']} })
    slot: Optional[str] = Field(default=None, description="""The field of the record that holds asserted_value, using the source's own name for it, e.g. enabled_by or has_input for a GO-CAM activity, or DB_Object_ID, DB:Reference, With/From, Evidence_Code or Qualifier for a GAF row. Needed when one record has several fields that could carry the same value.""", json_schema_extra = { "linkml_meta": {'domain_of': ['SourceDefect']} })
    requested_change: Optional[SourceDefectRequestedChangeEnum] = Field(default=None, description="""What the resource is asked to do. Distinguishes re-pointing a value from removing it, which an absent corrected_value cannot.""", json_schema_extra = { "linkml_meta": {'domain_of': ['SourceDefect']} })
    asserted_value: str = Field(default=..., description="""What the source currently says, as a CURIE where possible (e.g. AGI_LocusCode:AT2G45160 for the gene product, PMID:32213638 for the reference, IDA for the evidence code).""", json_schema_extra = { "linkml_meta": {'domain_of': ['SourceDefect']} })
    corrected_value: Optional[str] = Field(default=None, description="""What the source should say instead, as a CURIE, when it can be established (e.g. AGI_LocusCode:AT5G64610). Leave unset when the value is wrong but the right one is unknown (e.g. a mis-keyed reference whose intended paper cannot be identified).""", json_schema_extra = { "linkml_meta": {'domain_of': ['SourceDefect']} })
    corrected_label: Optional[str] = Field(default=None, description="""Human-readable label for corrected_value (e.g. \"HAM1 MYST histone acetyltransferase\").""", json_schema_extra = { "linkml_meta": {'domain_of': ['SourceDefect']} })
    cause: Optional[SourceDefectCauseEnum] = Field(default=None, description="""Most likely mechanism of the error, where it can be inferred.""", json_schema_extra = { "linkml_meta": {'domain_of': ['SourceDefect']} })
    confidence: SourceDefectConfidenceEnum = Field(default=..., description="""How firmly the defect is established.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ProposedOntologyChange', 'SourceDefect', 'RuleReview']} })
    explanation: str = Field(default=..., description="""Self-contained explanation suitable for pasting into a report to the resource's curators.""", json_schema_extra = { "linkml_meta": {'domain_of': ['SourceDefect']} })
    supported_by: Optional[list[SupportingTextInReference]] = Field(default=None, description="""Verbatim evidence for the defect (and for the corrected value).""", json_schema_extra = { "linkml_meta": {'domain_of': ['AlternativeRecordEvidence',
                       'GeneModelIssue',
                       'ProposedOntologyChange',
                       'SourceDefect',
                       'FindingReview',
                       'Review',
                       'CoreFunction',
                       'ProposedOntologyTerm',
                       'RuleReview',
                       'RuleReviewCorrection',
                       'RuleAnnotationAssessment',
                       'CuratedRule',
                       'ParsimonyAssessment',
                       'LiteratureSupportAssessment',
                       'ConditionOverlapAssessment',
                       'GOSpecificityAssessment',
                       'TaxonomicScopeAssessment',
                       'PredictionAssessment']} })
    report_status: Optional[SourceDefectReportStatusEnum] = Field(default=SourceDefectReportStatusEnum.NOT_REPORTED, description="""Where the upstream report stands.""", json_schema_extra = { "linkml_meta": {'domain_of': ['SourceDefect'], 'ifabsent': 'string(NOT_REPORTED)'} })
    report_url: Optional[str] = Field(default=None, description="""Link to the upstream ticket, email thread or helpdesk entry, once filed.""", json_schema_extra = { "linkml_meta": {'domain_of': ['SourceDefect']} })


class Finding(ConfiguredBaseModel):
    """
    A finding is a statement about a gene, which is supported by a reference. Similar to \"comments\" in uniprot
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://ai4curation.io/ai-gene-review'})

    statement: Optional[str] = Field(default=None, description="""Concise statement describing an aspect of the gene""", json_schema_extra = { "linkml_meta": {'domain_of': ['EvidenceItem', 'Finding'], 'recommended': True} })
    supporting_text: Optional[str] = Field(default=None, description="""Supporting text from the publication. This should be exact substrings. Different substrings can be broken up by '...'s. These substrings will be checked against the actual text of the paper. The value must contain verbatim source text, not an empty string or editorial commentary alone. Square brackets may interpolate editorial clarification inside a real quote; bracketed scientific notation from the source remains literal. Omit this optional field when no source quotation is being asserted. For example, you can say '...[CFAP300 shows] transport within cilia is IFT dependent...'""", json_schema_extra = { "linkml_meta": {'domain_of': ['SupportingText', 'EvidenceItem', 'Finding'],
         'implements': ['oa:exact'],
         'recommended': True} })
    reference_section_type: Optional[ManuscriptSection] = Field(default=None, description="""Type of section in the reference (e.g., 'ABSTRACT', 'METHODS', 'RESULTS', 'DISCUSSION')""", json_schema_extra = { "linkml_meta": {'domain_of': ['SupportingText', 'Finding'], 'recommended': True} })
    record_section: Optional[list[str]] = Field(default=None, description="""For a quote from a database record (currently a cached UniProt record: a flat file, `file:...-uniprot.txt`, or a UniSave snapshot, `file:...-record-evidence.yaml`), the section(s) of the record the quote comes from, as the line code followed, where the line code has one, by its topic: the comment topic for `CC` (e.g. `CC:CAUTION`, `CC:FUNCTION`, `CC:SUBCELLULAR LOCATION`), the feature key for `FT` (e.g. `FT:BINDING`), the database for `DR` (e.g. `DR:Pfam`), and `REF` for a citation block. Plain line codes are used otherwise (e.g. `DE`, `KW`). A quote whose `...`-separated parts come from different sections lists each once, in order. A quote whose text occurs in several sections (a short phrase found in both a keyword and a comment) has no established section and is left without a value. This is the database-record counterpart of `reference_section_type`, which describes manuscript sections. The value is derived from the cited file, so fill it with `just backfill-record-sections` rather than by hand; validation warns when a stated value disagrees with the cited file.""", json_schema_extra = { "linkml_meta": {'domain_of': ['SupportingText', 'Finding']} })
    support_role: Optional[SupportRoleEnum] = Field(default=None, description="""How this quote bears on the annotated term or core activity it sits under (on a reference's finding, the finding's statement). Absent means SUPPORTS: evidence for the term. Unlike `record_section`, which is derived from the cited file, this records the curator's intent, which no check can work out. Use CONSISTENT_WITH for a source that agrees with the term but is not evidence for it (typically a UniProt name, keyword or ARBA statement), and CONTRADICTS for a quote that stands against the term, including the keyword or ARBA line a wrong annotation rests on. What counts as evidence for the row's verdict: a SUPPORTS item always; a CONTRADICTS item on a REMOVE, MARK_AS_OVER_ANNOTATED or MODIFY row (a sign or lateral correction included), where it is the case for rejecting the term as written; on a NOT (negated) row, whose claim is the opposite of its term, a CONTRADICTS item counts unless the verdict withdraws the negation (REMOVE, MARK_AS_OVER_ANNOTATED), so refining a NOT term with MODIFY keeps it; a CONSISTENT_WITH item never. A UniProt label quote declared CONSISTENT_WITH or CONTRADICTS does not raise the per-quote label warnings, but is still a label, so it never clears `uniprot_quote_label_only_support`; a quote of only `DR   GO;` lines stays an error whatever its role. Prefer dropping a quote that repeats evidence already cited over declaring a role for it.""", json_schema_extra = { "linkml_meta": {'domain_of': ['SupportingText', 'Finding']} })
    finding_review: Optional[FindingReview] = Field(default=None, description="""Manual reviewer assessment of this specific finding - in particular whether the finding remains current, is disputed, or has been overturned/superseded by later evidence. Reviewer-supplied; distinct from the statement/supporting_text that describe the finding itself.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Finding']} })
    residue_mappings: Optional[list[ResidueMapping]] = Field(default=None, description="""Residues that this finding names by number, each given in the numbering the source used and, when that is not the displayed UniProt sequence, also in the displayed sequence. Papers often number residues on an isoform other than the one UniProt displays, so the same residue can appear under two numbers (RASAL2 Ser351 in isoform 2 is Ser203 in the displayed isoform). Both sides are checked against the real sequences.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Finding']} })

    @field_validator('record_section')
    def pattern_record_section(cls, v):
        pattern=re.compile(r"^(?:REF|[A-Z]{2}(?::[A-Za-z0-9][A-Za-z0-9 ,/_.()-]*)?)$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.match(element):
                    err_msg = f"Invalid record_section format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.match(v):
            err_msg = f"Invalid record_section format: {v}"
            raise ValueError(err_msg)
        return v


class FindingReview(ConfiguredBaseModel):
    """
    Manual reviewer assessment of a specific finding within a reference - in particular whether it remains current, is disputed, or has been overturned/superseded by later evidence. This is finer-grained than reference_review (which assesses the whole reference); a paper may contain some findings that stand and others that are overturned. All fields optional and reviewer-supplied.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://ai4curation.io/ai-gene-review',
         'slot_usage': {'supported_by': {'description': 'Evidence for this assessment, '
                                                        'including exact snippets from '
                                                        'the papers that contradict, '
                                                        'overturn, or corroborate the '
                                                        'original finding. Each '
                                                        'snippet is attributed to its '
                                                        'explicit reference_id, not '
                                                        "the parent finding's "
                                                        'publication.',
                                         'name': 'supported_by'}}})

    finding_status: Optional[FindingReviewStatusEnum] = Field(default=None, description="""Reviewer's assessment of the empirical standing of a specific finding in light of other evidence (e.g. whether it has been disputed or overturned).""", json_schema_extra = { "linkml_meta": {'domain_of': ['FindingReview']} })
    superseded_by: Optional[list[str]] = Field(default=None, description="""Reference(s) that dispute, correct, or overturn this finding. Used together with finding_status DISPUTED or OVERTURNED.""", json_schema_extra = { "linkml_meta": {'domain_of': ['FindingReview']} })
    review_notes: Optional[str] = Field(default=None, description="""Free-text note explaining the relevance/correctness judgment (e.g. what was verified, or why a citation is wrong, disputed, or low quality).""", json_schema_extra = { "linkml_meta": {'domain_of': ['ReferenceReview', 'ReferenceReplacement', 'FindingReview']} })
    supported_by: Optional[list[SupportingTextInReference]] = Field(default=None, description="""Evidence for this assessment, including exact snippets from the papers that contradict, overturn, or corroborate the original finding. Each snippet is attributed to its explicit reference_id, not the parent finding's publication.""", json_schema_extra = { "linkml_meta": {'domain_of': ['AlternativeRecordEvidence',
                       'GeneModelIssue',
                       'ProposedOntologyChange',
                       'SourceDefect',
                       'FindingReview',
                       'Review',
                       'CoreFunction',
                       'ProposedOntologyTerm',
                       'RuleReview',
                       'RuleReviewCorrection',
                       'RuleAnnotationAssessment',
                       'CuratedRule',
                       'ParsimonyAssessment',
                       'LiteratureSupportAssessment',
                       'ConditionOverlapAssessment',
                       'GOSpecificityAssessment',
                       'TaxonomicScopeAssessment',
                       'PredictionAssessment'],
         'recommended': True} })


class Descriptor(ConfiguredBaseModel):
    """
    A human-friendly descriptor with optional ontology/database grounding. The preferred_term may be more nuanced than the term label, and the term may be absent when no good identifier exists yet.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://ai4curation.io/ai-gene-review'})

    preferred_term: str = Field(default=..., json_schema_extra = { "linkml_meta": {'domain_of': ['Descriptor']} })
    description: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['GeneReview',
                       'AlternativeRecordEvidence',
                       'AlternativeProduct',
                       'GeneModelIssue',
                       'GeneModelComponent',
                       'FunctionalIsoform',
                       'Term',
                       'Descriptor',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModelScenario',
                       'ModuleNode',
                       'GoCamAssociation',
                       'GoCamReview',
                       'ParticipantSelector',
                       'ModuleConnection',
                       'CoreFunction',
                       'Experiment',
                       'RuleReview',
                       'CuratedRule',
                       'PredictionReview']} })
    term: Optional[Term] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['Descriptor', 'ExistingAnnotation', 'AnnotationExtension']} })
    evidence: Optional[list[EvidenceItem]] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['ReferenceProteomeAssessment',
                       'AlternativeRecord',
                       'Descriptor',
                       'ComplexUnit',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModelScenario',
                       'ModuleNode',
                       'ModulePart',
                       'ModuleVariantSet',
                       'ModuleAnnoton',
                       'GoCamAssociation',
                       'GoCamActivityReview',
                       'ParticipantSelector',
                       'ModuleContext',
                       'ModuleConnection',
                       'PaintLoss',
                       'BiologicalUnit',
                       'RuleReviewCorrection']} })
    notes: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['EvidenceItem',
                       'Descriptor',
                       'ComplexUnit',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModuleNode',
                       'Conformance',
                       'ModulePart',
                       'ModuleVariantSet',
                       'ModuleAnnoton',
                       'GoCamAssociation',
                       'Decomposition',
                       'ModuleAssociation',
                       'GoCamReview',
                       'GoCamActivityReview',
                       'ParticipantSelector',
                       'ModuleContext',
                       'ModuleConnection',
                       'BiologicalMeaningAssessment',
                       'BiologicalUnit',
                       'RuleConditionSet',
                       'RuleAnnotationAssessment',
                       'CuratedRule',
                       'CuratedRuleConditionSet',
                       'CuratedRuleCondition',
                       'ReplacedAnnotationSource',
                       'CuratedRuleValidationRun',
                       'ParsimonyAssessment',
                       'LiteratureSupportAssessment',
                       'ConditionOverlapAssessment',
                       'GOSpecificityAssessment',
                       'TaxonomicScopeAssessment']} })


class ChemicalEntityDescriptor(Descriptor):
    """
    A descriptor for a chemical entity, metabolite, cofactor, ion, or small molecule.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://ai4curation.io/ai-gene-review'})

    preferred_term: str = Field(default=..., json_schema_extra = { "linkml_meta": {'domain_of': ['Descriptor']} })
    description: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['GeneReview',
                       'AlternativeRecordEvidence',
                       'AlternativeProduct',
                       'GeneModelIssue',
                       'GeneModelComponent',
                       'FunctionalIsoform',
                       'Term',
                       'Descriptor',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModelScenario',
                       'ModuleNode',
                       'GoCamAssociation',
                       'GoCamReview',
                       'ParticipantSelector',
                       'ModuleConnection',
                       'CoreFunction',
                       'Experiment',
                       'RuleReview',
                       'CuratedRule',
                       'PredictionReview']} })
    term: Optional[Term] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['Descriptor', 'ExistingAnnotation', 'AnnotationExtension']} })
    evidence: Optional[list[EvidenceItem]] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['ReferenceProteomeAssessment',
                       'AlternativeRecord',
                       'Descriptor',
                       'ComplexUnit',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModelScenario',
                       'ModuleNode',
                       'ModulePart',
                       'ModuleVariantSet',
                       'ModuleAnnoton',
                       'GoCamAssociation',
                       'GoCamActivityReview',
                       'ParticipantSelector',
                       'ModuleContext',
                       'ModuleConnection',
                       'PaintLoss',
                       'BiologicalUnit',
                       'RuleReviewCorrection']} })
    notes: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['EvidenceItem',
                       'Descriptor',
                       'ComplexUnit',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModuleNode',
                       'Conformance',
                       'ModulePart',
                       'ModuleVariantSet',
                       'ModuleAnnoton',
                       'GoCamAssociation',
                       'Decomposition',
                       'ModuleAssociation',
                       'GoCamReview',
                       'GoCamActivityReview',
                       'ParticipantSelector',
                       'ModuleContext',
                       'ModuleConnection',
                       'BiologicalMeaningAssessment',
                       'BiologicalUnit',
                       'RuleConditionSet',
                       'RuleAnnotationAssessment',
                       'CuratedRule',
                       'CuratedRuleConditionSet',
                       'CuratedRuleCondition',
                       'ReplacedAnnotationSource',
                       'CuratedRuleValidationRun',
                       'ParsimonyAssessment',
                       'LiteratureSupportAssessment',
                       'ConditionOverlapAssessment',
                       'GOSpecificityAssessment',
                       'TaxonomicScopeAssessment']} })


class GeneDescriptor(Descriptor):
    """
    A descriptor for a gene or locus.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://ai4curation.io/ai-gene-review'})

    preferred_term: str = Field(default=..., json_schema_extra = { "linkml_meta": {'domain_of': ['Descriptor']} })
    description: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['GeneReview',
                       'AlternativeRecordEvidence',
                       'AlternativeProduct',
                       'GeneModelIssue',
                       'GeneModelComponent',
                       'FunctionalIsoform',
                       'Term',
                       'Descriptor',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModelScenario',
                       'ModuleNode',
                       'GoCamAssociation',
                       'GoCamReview',
                       'ParticipantSelector',
                       'ModuleConnection',
                       'CoreFunction',
                       'Experiment',
                       'RuleReview',
                       'CuratedRule',
                       'PredictionReview']} })
    term: Optional[Term] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['Descriptor', 'ExistingAnnotation', 'AnnotationExtension']} })
    evidence: Optional[list[EvidenceItem]] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['ReferenceProteomeAssessment',
                       'AlternativeRecord',
                       'Descriptor',
                       'ComplexUnit',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModelScenario',
                       'ModuleNode',
                       'ModulePart',
                       'ModuleVariantSet',
                       'ModuleAnnoton',
                       'GoCamAssociation',
                       'GoCamActivityReview',
                       'ParticipantSelector',
                       'ModuleContext',
                       'ModuleConnection',
                       'PaintLoss',
                       'BiologicalUnit',
                       'RuleReviewCorrection']} })
    notes: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['EvidenceItem',
                       'Descriptor',
                       'ComplexUnit',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModuleNode',
                       'Conformance',
                       'ModulePart',
                       'ModuleVariantSet',
                       'ModuleAnnoton',
                       'GoCamAssociation',
                       'Decomposition',
                       'ModuleAssociation',
                       'GoCamReview',
                       'GoCamActivityReview',
                       'ParticipantSelector',
                       'ModuleContext',
                       'ModuleConnection',
                       'BiologicalMeaningAssessment',
                       'BiologicalUnit',
                       'RuleConditionSet',
                       'RuleAnnotationAssessment',
                       'CuratedRule',
                       'CuratedRuleConditionSet',
                       'CuratedRuleCondition',
                       'ReplacedAnnotationSource',
                       'CuratedRuleValidationRun',
                       'ParsimonyAssessment',
                       'LiteratureSupportAssessment',
                       'ConditionOverlapAssessment',
                       'GOSpecificityAssessment',
                       'TaxonomicScopeAssessment']} })


class GeneProductDescriptor(Descriptor):
    """
    A descriptor for a gene product, protein, isoform, or gene-product form.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://ai4curation.io/ai-gene-review'})

    preferred_term: str = Field(default=..., json_schema_extra = { "linkml_meta": {'domain_of': ['Descriptor']} })
    description: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['GeneReview',
                       'AlternativeRecordEvidence',
                       'AlternativeProduct',
                       'GeneModelIssue',
                       'GeneModelComponent',
                       'FunctionalIsoform',
                       'Term',
                       'Descriptor',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModelScenario',
                       'ModuleNode',
                       'GoCamAssociation',
                       'GoCamReview',
                       'ParticipantSelector',
                       'ModuleConnection',
                       'CoreFunction',
                       'Experiment',
                       'RuleReview',
                       'CuratedRule',
                       'PredictionReview']} })
    term: Optional[Term] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['Descriptor', 'ExistingAnnotation', 'AnnotationExtension']} })
    evidence: Optional[list[EvidenceItem]] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['ReferenceProteomeAssessment',
                       'AlternativeRecord',
                       'Descriptor',
                       'ComplexUnit',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModelScenario',
                       'ModuleNode',
                       'ModulePart',
                       'ModuleVariantSet',
                       'ModuleAnnoton',
                       'GoCamAssociation',
                       'GoCamActivityReview',
                       'ParticipantSelector',
                       'ModuleContext',
                       'ModuleConnection',
                       'PaintLoss',
                       'BiologicalUnit',
                       'RuleReviewCorrection']} })
    notes: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['EvidenceItem',
                       'Descriptor',
                       'ComplexUnit',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModuleNode',
                       'Conformance',
                       'ModulePart',
                       'ModuleVariantSet',
                       'ModuleAnnoton',
                       'GoCamAssociation',
                       'Decomposition',
                       'ModuleAssociation',
                       'GoCamReview',
                       'GoCamActivityReview',
                       'ParticipantSelector',
                       'ModuleContext',
                       'ModuleConnection',
                       'BiologicalMeaningAssessment',
                       'BiologicalUnit',
                       'RuleConditionSet',
                       'RuleAnnotationAssessment',
                       'CuratedRule',
                       'CuratedRuleConditionSet',
                       'CuratedRuleCondition',
                       'ReplacedAnnotationSource',
                       'CuratedRuleValidationRun',
                       'ParsimonyAssessment',
                       'LiteratureSupportAssessment',
                       'ConditionOverlapAssessment',
                       'GOSpecificityAssessment',
                       'TaxonomicScopeAssessment']} })


class FamilyDescriptor(Descriptor):
    """
    A descriptor for a protein family, orthogroup, or other evolutionary grouping.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://ai4curation.io/ai-gene-review'})

    family_terms: Optional[list[Term]] = Field(default=None, description="""Multiple family-level ontology/database groundings when this descriptor intentionally abstracts over more than one family, such as a conserved role split across multiple PANTHER PTHR families. Use the inherited term slot for the ordinary single-family case.""", json_schema_extra = { "linkml_meta": {'domain_of': ['FamilyDescriptor']} })
    representative_members: Optional[list[GeneProductDescriptor]] = Field(default=None, description="""Representative concrete members used to orient the family. These are examples, not an exhaustive member list and not a claim that the module is limited to these proteins.""", json_schema_extra = { "linkml_meta": {'domain_of': ['FamilyDescriptor']} })
    ancestral_nodes: Optional[list[AncestralNodeDescriptor]] = Field(default=None, description="""PANTHER/PAINT ancestral node(s) at which the associated function is inferred to have arisen (or to have been present in the last common ancestor). Unlike representative_members, which only give orienting examples, an ancestral node makes a clade-level evolutionary claim: extant descendants are inferred to retain the function unless there is evidence of divergence, neofunctionalization, or loss of key residues.""", json_schema_extra = { "linkml_meta": {'domain_of': ['FamilyDescriptor']} })
    clade_nodes: Optional[list[CladeNodeDescriptor]] = Field(default=None, description="""PANTHER tree node(s) whose descendants are among the proteins this descriptor means. A clade node adds members: the descriptor selects the union of the proteins below its clade nodes and the proteins matched by its term and family_terms. It never narrows those other groundings, so a node may cover only part of the intended group (one phylum's clade, say) beside family_terms that cover the rest. Use this when no single subfamily covers the intended ortholog group (PANTHER may split one group between subfamilies of the same name) or when part of the group has a clean node and part does not. A clade node states membership only: it makes no claim that a function arose at the node, and needs no PAINT IBD. The descriptor must also name the PANTHER family (in term or family_terms) whose tree the node belongs to. Representative members that are leaves of that tree must sit below one of the nodes.""", json_schema_extra = { "linkml_meta": {'domain_of': ['FamilyDescriptor']} })
    preferred_term: str = Field(default=..., json_schema_extra = { "linkml_meta": {'domain_of': ['Descriptor']} })
    description: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['GeneReview',
                       'AlternativeRecordEvidence',
                       'AlternativeProduct',
                       'GeneModelIssue',
                       'GeneModelComponent',
                       'FunctionalIsoform',
                       'Term',
                       'Descriptor',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModelScenario',
                       'ModuleNode',
                       'GoCamAssociation',
                       'GoCamReview',
                       'ParticipantSelector',
                       'ModuleConnection',
                       'CoreFunction',
                       'Experiment',
                       'RuleReview',
                       'CuratedRule',
                       'PredictionReview']} })
    term: Optional[Term] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['Descriptor', 'ExistingAnnotation', 'AnnotationExtension']} })
    evidence: Optional[list[EvidenceItem]] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['ReferenceProteomeAssessment',
                       'AlternativeRecord',
                       'Descriptor',
                       'ComplexUnit',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModelScenario',
                       'ModuleNode',
                       'ModulePart',
                       'ModuleVariantSet',
                       'ModuleAnnoton',
                       'GoCamAssociation',
                       'GoCamActivityReview',
                       'ParticipantSelector',
                       'ModuleContext',
                       'ModuleConnection',
                       'PaintLoss',
                       'BiologicalUnit',
                       'RuleReviewCorrection']} })
    notes: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['EvidenceItem',
                       'Descriptor',
                       'ComplexUnit',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModuleNode',
                       'Conformance',
                       'ModulePart',
                       'ModuleVariantSet',
                       'ModuleAnnoton',
                       'GoCamAssociation',
                       'Decomposition',
                       'ModuleAssociation',
                       'GoCamReview',
                       'GoCamActivityReview',
                       'ParticipantSelector',
                       'ModuleContext',
                       'ModuleConnection',
                       'BiologicalMeaningAssessment',
                       'BiologicalUnit',
                       'RuleConditionSet',
                       'RuleAnnotationAssessment',
                       'CuratedRule',
                       'CuratedRuleConditionSet',
                       'CuratedRuleCondition',
                       'ReplacedAnnotationSource',
                       'CuratedRuleValidationRun',
                       'ParsimonyAssessment',
                       'LiteratureSupportAssessment',
                       'ConditionOverlapAssessment',
                       'GOSpecificityAssessment',
                       'TaxonomicScopeAssessment']} })


class CladeNodeDescriptor(Descriptor):
    """
    A PANTHER tree node (a PTN identifier, e.g. PANTHER:PTN001252392) used to delimit a clade: the extant proteins below the node. It states membership only. Unlike an AncestralNodeDescriptor it does not say that a function arose at, or was present in, the ancestor the node represents. PTN identifiers are designed to carry forward between PANTHER releases, which subfamily identifiers do not. Use the description to say what the clade covers and what it leaves out.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://ai4curation.io/ai-gene-review'})

    preferred_term: str = Field(default=..., json_schema_extra = { "linkml_meta": {'domain_of': ['Descriptor']} })
    description: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['GeneReview',
                       'AlternativeRecordEvidence',
                       'AlternativeProduct',
                       'GeneModelIssue',
                       'GeneModelComponent',
                       'FunctionalIsoform',
                       'Term',
                       'Descriptor',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModelScenario',
                       'ModuleNode',
                       'GoCamAssociation',
                       'GoCamReview',
                       'ParticipantSelector',
                       'ModuleConnection',
                       'CoreFunction',
                       'Experiment',
                       'RuleReview',
                       'CuratedRule',
                       'PredictionReview']} })
    term: Optional[Term] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['Descriptor', 'ExistingAnnotation', 'AnnotationExtension']} })
    evidence: Optional[list[EvidenceItem]] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['ReferenceProteomeAssessment',
                       'AlternativeRecord',
                       'Descriptor',
                       'ComplexUnit',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModelScenario',
                       'ModuleNode',
                       'ModulePart',
                       'ModuleVariantSet',
                       'ModuleAnnoton',
                       'GoCamAssociation',
                       'GoCamActivityReview',
                       'ParticipantSelector',
                       'ModuleContext',
                       'ModuleConnection',
                       'PaintLoss',
                       'BiologicalUnit',
                       'RuleReviewCorrection']} })
    notes: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['EvidenceItem',
                       'Descriptor',
                       'ComplexUnit',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModuleNode',
                       'Conformance',
                       'ModulePart',
                       'ModuleVariantSet',
                       'ModuleAnnoton',
                       'GoCamAssociation',
                       'Decomposition',
                       'ModuleAssociation',
                       'GoCamReview',
                       'GoCamActivityReview',
                       'ParticipantSelector',
                       'ModuleContext',
                       'ModuleConnection',
                       'BiologicalMeaningAssessment',
                       'BiologicalUnit',
                       'RuleConditionSet',
                       'RuleAnnotationAssessment',
                       'CuratedRule',
                       'CuratedRuleConditionSet',
                       'CuratedRuleCondition',
                       'ReplacedAnnotationSource',
                       'CuratedRuleValidationRun',
                       'ParsimonyAssessment',
                       'LiteratureSupportAssessment',
                       'ConditionOverlapAssessment',
                       'GOSpecificityAssessment',
                       'TaxonomicScopeAssessment']} })


class AncestralNodeDescriptor(Descriptor):
    """
    A PANTHER/PAINT ancestral node (a PTN identifier, e.g. PANTHER:PTN000299444) used to ground an evolutionary inference about a function. Asserting an ancestral node states that the function associated with the enclosing annoton is inferred to have arisen at, or been present in, the last common ancestor represented by this node, and is therefore inferred to be retained in extant descendant proteins barring divergence, neofunctionalization, or loss of key residues. This is a stronger, clade-level claim than a representative member. Such nodes can be resolved from the IBA WITH/FROM column (GO_REF:0000033) of a representative member's GOA record rather than guessed.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://ai4curation.io/ai-gene-review'})

    preferred_term: str = Field(default=..., json_schema_extra = { "linkml_meta": {'domain_of': ['Descriptor']} })
    description: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['GeneReview',
                       'AlternativeRecordEvidence',
                       'AlternativeProduct',
                       'GeneModelIssue',
                       'GeneModelComponent',
                       'FunctionalIsoform',
                       'Term',
                       'Descriptor',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModelScenario',
                       'ModuleNode',
                       'GoCamAssociation',
                       'GoCamReview',
                       'ParticipantSelector',
                       'ModuleConnection',
                       'CoreFunction',
                       'Experiment',
                       'RuleReview',
                       'CuratedRule',
                       'PredictionReview']} })
    term: Optional[Term] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['Descriptor', 'ExistingAnnotation', 'AnnotationExtension']} })
    evidence: Optional[list[EvidenceItem]] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['ReferenceProteomeAssessment',
                       'AlternativeRecord',
                       'Descriptor',
                       'ComplexUnit',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModelScenario',
                       'ModuleNode',
                       'ModulePart',
                       'ModuleVariantSet',
                       'ModuleAnnoton',
                       'GoCamAssociation',
                       'GoCamActivityReview',
                       'ParticipantSelector',
                       'ModuleContext',
                       'ModuleConnection',
                       'PaintLoss',
                       'BiologicalUnit',
                       'RuleReviewCorrection']} })
    notes: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['EvidenceItem',
                       'Descriptor',
                       'ComplexUnit',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModuleNode',
                       'Conformance',
                       'ModulePart',
                       'ModuleVariantSet',
                       'ModuleAnnoton',
                       'GoCamAssociation',
                       'Decomposition',
                       'ModuleAssociation',
                       'GoCamReview',
                       'GoCamActivityReview',
                       'ParticipantSelector',
                       'ModuleContext',
                       'ModuleConnection',
                       'BiologicalMeaningAssessment',
                       'BiologicalUnit',
                       'RuleConditionSet',
                       'RuleAnnotationAssessment',
                       'CuratedRule',
                       'CuratedRuleConditionSet',
                       'CuratedRuleCondition',
                       'ReplacedAnnotationSource',
                       'CuratedRuleValidationRun',
                       'ParsimonyAssessment',
                       'LiteratureSupportAssessment',
                       'ConditionOverlapAssessment',
                       'GOSpecificityAssessment',
                       'TaxonomicScopeAssessment']} })


class DomainDescriptor(Descriptor):
    """
    A descriptor for a protein domain, motif, site, or architectural feature.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://ai4curation.io/ai-gene-review'})

    preferred_term: str = Field(default=..., json_schema_extra = { "linkml_meta": {'domain_of': ['Descriptor']} })
    description: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['GeneReview',
                       'AlternativeRecordEvidence',
                       'AlternativeProduct',
                       'GeneModelIssue',
                       'GeneModelComponent',
                       'FunctionalIsoform',
                       'Term',
                       'Descriptor',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModelScenario',
                       'ModuleNode',
                       'GoCamAssociation',
                       'GoCamReview',
                       'ParticipantSelector',
                       'ModuleConnection',
                       'CoreFunction',
                       'Experiment',
                       'RuleReview',
                       'CuratedRule',
                       'PredictionReview']} })
    term: Optional[Term] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['Descriptor', 'ExistingAnnotation', 'AnnotationExtension']} })
    evidence: Optional[list[EvidenceItem]] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['ReferenceProteomeAssessment',
                       'AlternativeRecord',
                       'Descriptor',
                       'ComplexUnit',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModelScenario',
                       'ModuleNode',
                       'ModulePart',
                       'ModuleVariantSet',
                       'ModuleAnnoton',
                       'GoCamAssociation',
                       'GoCamActivityReview',
                       'ParticipantSelector',
                       'ModuleContext',
                       'ModuleConnection',
                       'PaintLoss',
                       'BiologicalUnit',
                       'RuleReviewCorrection']} })
    notes: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['EvidenceItem',
                       'Descriptor',
                       'ComplexUnit',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModuleNode',
                       'Conformance',
                       'ModulePart',
                       'ModuleVariantSet',
                       'ModuleAnnoton',
                       'GoCamAssociation',
                       'Decomposition',
                       'ModuleAssociation',
                       'GoCamReview',
                       'GoCamActivityReview',
                       'ParticipantSelector',
                       'ModuleContext',
                       'ModuleConnection',
                       'BiologicalMeaningAssessment',
                       'BiologicalUnit',
                       'RuleConditionSet',
                       'RuleAnnotationAssessment',
                       'CuratedRule',
                       'CuratedRuleConditionSet',
                       'CuratedRuleCondition',
                       'ReplacedAnnotationSource',
                       'CuratedRuleValidationRun',
                       'ParsimonyAssessment',
                       'LiteratureSupportAssessment',
                       'ConditionOverlapAssessment',
                       'GOSpecificityAssessment',
                       'TaxonomicScopeAssessment']} })


class CellularComponentDescriptor(Descriptor):
    """
    A descriptor for a cellular component, organelle, compartment, or complex location.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://ai4curation.io/ai-gene-review'})

    preferred_term: str = Field(default=..., json_schema_extra = { "linkml_meta": {'domain_of': ['Descriptor']} })
    description: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['GeneReview',
                       'AlternativeRecordEvidence',
                       'AlternativeProduct',
                       'GeneModelIssue',
                       'GeneModelComponent',
                       'FunctionalIsoform',
                       'Term',
                       'Descriptor',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModelScenario',
                       'ModuleNode',
                       'GoCamAssociation',
                       'GoCamReview',
                       'ParticipantSelector',
                       'ModuleConnection',
                       'CoreFunction',
                       'Experiment',
                       'RuleReview',
                       'CuratedRule',
                       'PredictionReview']} })
    term: Optional[Term] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['Descriptor', 'ExistingAnnotation', 'AnnotationExtension']} })
    evidence: Optional[list[EvidenceItem]] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['ReferenceProteomeAssessment',
                       'AlternativeRecord',
                       'Descriptor',
                       'ComplexUnit',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModelScenario',
                       'ModuleNode',
                       'ModulePart',
                       'ModuleVariantSet',
                       'ModuleAnnoton',
                       'GoCamAssociation',
                       'GoCamActivityReview',
                       'ParticipantSelector',
                       'ModuleContext',
                       'ModuleConnection',
                       'PaintLoss',
                       'BiologicalUnit',
                       'RuleReviewCorrection']} })
    notes: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['EvidenceItem',
                       'Descriptor',
                       'ComplexUnit',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModuleNode',
                       'Conformance',
                       'ModulePart',
                       'ModuleVariantSet',
                       'ModuleAnnoton',
                       'GoCamAssociation',
                       'Decomposition',
                       'ModuleAssociation',
                       'GoCamReview',
                       'GoCamActivityReview',
                       'ParticipantSelector',
                       'ModuleContext',
                       'ModuleConnection',
                       'BiologicalMeaningAssessment',
                       'BiologicalUnit',
                       'RuleConditionSet',
                       'RuleAnnotationAssessment',
                       'CuratedRule',
                       'CuratedRuleConditionSet',
                       'CuratedRuleCondition',
                       'ReplacedAnnotationSource',
                       'CuratedRuleValidationRun',
                       'ParsimonyAssessment',
                       'LiteratureSupportAssessment',
                       'ConditionOverlapAssessment',
                       'GOSpecificityAssessment',
                       'TaxonomicScopeAssessment']} })


class ProteinComplexDescriptor(CellularComponentDescriptor):
    """
    A descriptor for a protein-containing complex or subcomplex.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://ai4curation.io/ai-gene-review'})

    active_units: Optional[list[ComplexUnit]] = Field(default=None, description="""Active units or role-bearing components of the complex. This is used to avoid leaving functionally important complex structure as prose. The module engine (module_logic) evaluates a complex with active units as a conjunction: the complex step holds in a context only when every listed unit holds, each through its own participant selector. List the units that must all be present, which can be a discriminating subset of the subunits; a unit that is common to unrelated complexes or is not required belongs in prose, not in this list.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ProteinComplexDescriptor']} })
    preferred_term: str = Field(default=..., json_schema_extra = { "linkml_meta": {'domain_of': ['Descriptor']} })
    description: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['GeneReview',
                       'AlternativeRecordEvidence',
                       'AlternativeProduct',
                       'GeneModelIssue',
                       'GeneModelComponent',
                       'FunctionalIsoform',
                       'Term',
                       'Descriptor',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModelScenario',
                       'ModuleNode',
                       'GoCamAssociation',
                       'GoCamReview',
                       'ParticipantSelector',
                       'ModuleConnection',
                       'CoreFunction',
                       'Experiment',
                       'RuleReview',
                       'CuratedRule',
                       'PredictionReview']} })
    term: Optional[Term] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['Descriptor', 'ExistingAnnotation', 'AnnotationExtension']} })
    evidence: Optional[list[EvidenceItem]] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['ReferenceProteomeAssessment',
                       'AlternativeRecord',
                       'Descriptor',
                       'ComplexUnit',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModelScenario',
                       'ModuleNode',
                       'ModulePart',
                       'ModuleVariantSet',
                       'ModuleAnnoton',
                       'GoCamAssociation',
                       'GoCamActivityReview',
                       'ParticipantSelector',
                       'ModuleContext',
                       'ModuleConnection',
                       'PaintLoss',
                       'BiologicalUnit',
                       'RuleReviewCorrection']} })
    notes: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['EvidenceItem',
                       'Descriptor',
                       'ComplexUnit',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModuleNode',
                       'Conformance',
                       'ModulePart',
                       'ModuleVariantSet',
                       'ModuleAnnoton',
                       'GoCamAssociation',
                       'Decomposition',
                       'ModuleAssociation',
                       'GoCamReview',
                       'GoCamActivityReview',
                       'ParticipantSelector',
                       'ModuleContext',
                       'ModuleConnection',
                       'BiologicalMeaningAssessment',
                       'BiologicalUnit',
                       'RuleConditionSet',
                       'RuleAnnotationAssessment',
                       'CuratedRule',
                       'CuratedRuleConditionSet',
                       'CuratedRuleCondition',
                       'ReplacedAnnotationSource',
                       'CuratedRuleValidationRun',
                       'ParsimonyAssessment',
                       'LiteratureSupportAssessment',
                       'ConditionOverlapAssessment',
                       'GOSpecificityAssessment',
                       'TaxonomicScopeAssessment']} })


class ComplexUnit(ConfiguredBaseModel):
    """
    A role-bearing unit within a protein complex descriptor.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://ai4curation.io/ai-gene-review'})

    id: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['GeneReview',
                       'AlternativeRecord',
                       'AlternativeProduct',
                       'FunctionalIsoform',
                       'Term',
                       'Reference',
                       'ComplexUnit',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModelScenario',
                       'ModuleNode',
                       'ModuleVariantSet',
                       'ModuleAnnoton',
                       'RuleReview',
                       'CuratedRule',
                       'RuleReviewEntry',
                       'PredictionReview']} })
    label: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['Term',
                       'ComplexUnit',
                       'ModelScenario',
                       'ModuleNode',
                       'ModuleVariantSet',
                       'ModuleAnnoton',
                       'RuleCondition',
                       'RuleAnnotationAssessment',
                       'CuratedRuleCondition',
                       'RuleReviewEntry']} })
    participant: Optional[ParticipantSelector] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['ComplexUnit', 'ModuleAnnoton']} })
    role: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['ComplexUnit', 'ModulePart', 'ResidueClaim']} })
    stoichiometry: Optional[str] = Field(default=None, description="""Optional stoichiometry or copy-number statement when known.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ComplexUnit']} })
    function: Optional[MolecularFunctionDescriptor] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['ComplexUnit', 'ModuleAnnoton']} })
    evidence: Optional[list[EvidenceItem]] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['ReferenceProteomeAssessment',
                       'AlternativeRecord',
                       'Descriptor',
                       'ComplexUnit',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModelScenario',
                       'ModuleNode',
                       'ModulePart',
                       'ModuleVariantSet',
                       'ModuleAnnoton',
                       'GoCamAssociation',
                       'GoCamActivityReview',
                       'ParticipantSelector',
                       'ModuleContext',
                       'ModuleConnection',
                       'PaintLoss',
                       'BiologicalUnit',
                       'RuleReviewCorrection']} })
    notes: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['EvidenceItem',
                       'Descriptor',
                       'ComplexUnit',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModuleNode',
                       'Conformance',
                       'ModulePart',
                       'ModuleVariantSet',
                       'ModuleAnnoton',
                       'GoCamAssociation',
                       'Decomposition',
                       'ModuleAssociation',
                       'GoCamReview',
                       'GoCamActivityReview',
                       'ParticipantSelector',
                       'ModuleContext',
                       'ModuleConnection',
                       'BiologicalMeaningAssessment',
                       'BiologicalUnit',
                       'RuleConditionSet',
                       'RuleAnnotationAssessment',
                       'CuratedRule',
                       'CuratedRuleConditionSet',
                       'CuratedRuleCondition',
                       'ReplacedAnnotationSource',
                       'CuratedRuleValidationRun',
                       'ParsimonyAssessment',
                       'LiteratureSupportAssessment',
                       'ConditionOverlapAssessment',
                       'GOSpecificityAssessment',
                       'TaxonomicScopeAssessment']} })


class CellTypeDescriptor(Descriptor):
    """
    A descriptor for a cell type or cell state.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://ai4curation.io/ai-gene-review'})

    preferred_term: str = Field(default=..., json_schema_extra = { "linkml_meta": {'domain_of': ['Descriptor']} })
    description: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['GeneReview',
                       'AlternativeRecordEvidence',
                       'AlternativeProduct',
                       'GeneModelIssue',
                       'GeneModelComponent',
                       'FunctionalIsoform',
                       'Term',
                       'Descriptor',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModelScenario',
                       'ModuleNode',
                       'GoCamAssociation',
                       'GoCamReview',
                       'ParticipantSelector',
                       'ModuleConnection',
                       'CoreFunction',
                       'Experiment',
                       'RuleReview',
                       'CuratedRule',
                       'PredictionReview']} })
    term: Optional[Term] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['Descriptor', 'ExistingAnnotation', 'AnnotationExtension']} })
    evidence: Optional[list[EvidenceItem]] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['ReferenceProteomeAssessment',
                       'AlternativeRecord',
                       'Descriptor',
                       'ComplexUnit',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModelScenario',
                       'ModuleNode',
                       'ModulePart',
                       'ModuleVariantSet',
                       'ModuleAnnoton',
                       'GoCamAssociation',
                       'GoCamActivityReview',
                       'ParticipantSelector',
                       'ModuleContext',
                       'ModuleConnection',
                       'PaintLoss',
                       'BiologicalUnit',
                       'RuleReviewCorrection']} })
    notes: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['EvidenceItem',
                       'Descriptor',
                       'ComplexUnit',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModuleNode',
                       'Conformance',
                       'ModulePart',
                       'ModuleVariantSet',
                       'ModuleAnnoton',
                       'GoCamAssociation',
                       'Decomposition',
                       'ModuleAssociation',
                       'GoCamReview',
                       'GoCamActivityReview',
                       'ParticipantSelector',
                       'ModuleContext',
                       'ModuleConnection',
                       'BiologicalMeaningAssessment',
                       'BiologicalUnit',
                       'RuleConditionSet',
                       'RuleAnnotationAssessment',
                       'CuratedRule',
                       'CuratedRuleConditionSet',
                       'CuratedRuleCondition',
                       'ReplacedAnnotationSource',
                       'CuratedRuleValidationRun',
                       'ParsimonyAssessment',
                       'LiteratureSupportAssessment',
                       'ConditionOverlapAssessment',
                       'GOSpecificityAssessment',
                       'TaxonomicScopeAssessment']} })


class AnatomicalEntityDescriptor(Descriptor):
    """
    A descriptor for an anatomical entity, tissue, organismal region, or structure.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://ai4curation.io/ai-gene-review'})

    preferred_term: str = Field(default=..., json_schema_extra = { "linkml_meta": {'domain_of': ['Descriptor']} })
    description: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['GeneReview',
                       'AlternativeRecordEvidence',
                       'AlternativeProduct',
                       'GeneModelIssue',
                       'GeneModelComponent',
                       'FunctionalIsoform',
                       'Term',
                       'Descriptor',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModelScenario',
                       'ModuleNode',
                       'GoCamAssociation',
                       'GoCamReview',
                       'ParticipantSelector',
                       'ModuleConnection',
                       'CoreFunction',
                       'Experiment',
                       'RuleReview',
                       'CuratedRule',
                       'PredictionReview']} })
    term: Optional[Term] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['Descriptor', 'ExistingAnnotation', 'AnnotationExtension']} })
    evidence: Optional[list[EvidenceItem]] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['ReferenceProteomeAssessment',
                       'AlternativeRecord',
                       'Descriptor',
                       'ComplexUnit',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModelScenario',
                       'ModuleNode',
                       'ModulePart',
                       'ModuleVariantSet',
                       'ModuleAnnoton',
                       'GoCamAssociation',
                       'GoCamActivityReview',
                       'ParticipantSelector',
                       'ModuleContext',
                       'ModuleConnection',
                       'PaintLoss',
                       'BiologicalUnit',
                       'RuleReviewCorrection']} })
    notes: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['EvidenceItem',
                       'Descriptor',
                       'ComplexUnit',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModuleNode',
                       'Conformance',
                       'ModulePart',
                       'ModuleVariantSet',
                       'ModuleAnnoton',
                       'GoCamAssociation',
                       'Decomposition',
                       'ModuleAssociation',
                       'GoCamReview',
                       'GoCamActivityReview',
                       'ParticipantSelector',
                       'ModuleContext',
                       'ModuleConnection',
                       'BiologicalMeaningAssessment',
                       'BiologicalUnit',
                       'RuleConditionSet',
                       'RuleAnnotationAssessment',
                       'CuratedRule',
                       'CuratedRuleConditionSet',
                       'CuratedRuleCondition',
                       'ReplacedAnnotationSource',
                       'CuratedRuleValidationRun',
                       'ParsimonyAssessment',
                       'LiteratureSupportAssessment',
                       'ConditionOverlapAssessment',
                       'GOSpecificityAssessment',
                       'TaxonomicScopeAssessment']} })


class DevelopmentalStageDescriptor(Descriptor):
    """
    A descriptor for a developmental stage, life-cycle stage, or temporal window.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://ai4curation.io/ai-gene-review'})

    preferred_term: str = Field(default=..., json_schema_extra = { "linkml_meta": {'domain_of': ['Descriptor']} })
    description: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['GeneReview',
                       'AlternativeRecordEvidence',
                       'AlternativeProduct',
                       'GeneModelIssue',
                       'GeneModelComponent',
                       'FunctionalIsoform',
                       'Term',
                       'Descriptor',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModelScenario',
                       'ModuleNode',
                       'GoCamAssociation',
                       'GoCamReview',
                       'ParticipantSelector',
                       'ModuleConnection',
                       'CoreFunction',
                       'Experiment',
                       'RuleReview',
                       'CuratedRule',
                       'PredictionReview']} })
    term: Optional[Term] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['Descriptor', 'ExistingAnnotation', 'AnnotationExtension']} })
    evidence: Optional[list[EvidenceItem]] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['ReferenceProteomeAssessment',
                       'AlternativeRecord',
                       'Descriptor',
                       'ComplexUnit',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModelScenario',
                       'ModuleNode',
                       'ModulePart',
                       'ModuleVariantSet',
                       'ModuleAnnoton',
                       'GoCamAssociation',
                       'GoCamActivityReview',
                       'ParticipantSelector',
                       'ModuleContext',
                       'ModuleConnection',
                       'PaintLoss',
                       'BiologicalUnit',
                       'RuleReviewCorrection']} })
    notes: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['EvidenceItem',
                       'Descriptor',
                       'ComplexUnit',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModuleNode',
                       'Conformance',
                       'ModulePart',
                       'ModuleVariantSet',
                       'ModuleAnnoton',
                       'GoCamAssociation',
                       'Decomposition',
                       'ModuleAssociation',
                       'GoCamReview',
                       'GoCamActivityReview',
                       'ParticipantSelector',
                       'ModuleContext',
                       'ModuleConnection',
                       'BiologicalMeaningAssessment',
                       'BiologicalUnit',
                       'RuleConditionSet',
                       'RuleAnnotationAssessment',
                       'CuratedRule',
                       'CuratedRuleConditionSet',
                       'CuratedRuleCondition',
                       'ReplacedAnnotationSource',
                       'CuratedRuleValidationRun',
                       'ParsimonyAssessment',
                       'LiteratureSupportAssessment',
                       'ConditionOverlapAssessment',
                       'GOSpecificityAssessment',
                       'TaxonomicScopeAssessment']} })


class TaxonDescriptor(Descriptor):
    """
    A descriptor for a taxon or taxonomic scope.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://ai4curation.io/ai-gene-review'})

    preferred_term: str = Field(default=..., json_schema_extra = { "linkml_meta": {'domain_of': ['Descriptor']} })
    description: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['GeneReview',
                       'AlternativeRecordEvidence',
                       'AlternativeProduct',
                       'GeneModelIssue',
                       'GeneModelComponent',
                       'FunctionalIsoform',
                       'Term',
                       'Descriptor',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModelScenario',
                       'ModuleNode',
                       'GoCamAssociation',
                       'GoCamReview',
                       'ParticipantSelector',
                       'ModuleConnection',
                       'CoreFunction',
                       'Experiment',
                       'RuleReview',
                       'CuratedRule',
                       'PredictionReview']} })
    term: Optional[Term] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['Descriptor', 'ExistingAnnotation', 'AnnotationExtension']} })
    evidence: Optional[list[EvidenceItem]] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['ReferenceProteomeAssessment',
                       'AlternativeRecord',
                       'Descriptor',
                       'ComplexUnit',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModelScenario',
                       'ModuleNode',
                       'ModulePart',
                       'ModuleVariantSet',
                       'ModuleAnnoton',
                       'GoCamAssociation',
                       'GoCamActivityReview',
                       'ParticipantSelector',
                       'ModuleContext',
                       'ModuleConnection',
                       'PaintLoss',
                       'BiologicalUnit',
                       'RuleReviewCorrection']} })
    notes: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['EvidenceItem',
                       'Descriptor',
                       'ComplexUnit',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModuleNode',
                       'Conformance',
                       'ModulePart',
                       'ModuleVariantSet',
                       'ModuleAnnoton',
                       'GoCamAssociation',
                       'Decomposition',
                       'ModuleAssociation',
                       'GoCamReview',
                       'GoCamActivityReview',
                       'ParticipantSelector',
                       'ModuleContext',
                       'ModuleConnection',
                       'BiologicalMeaningAssessment',
                       'BiologicalUnit',
                       'RuleConditionSet',
                       'RuleAnnotationAssessment',
                       'CuratedRule',
                       'CuratedRuleConditionSet',
                       'CuratedRuleCondition',
                       'ReplacedAnnotationSource',
                       'CuratedRuleValidationRun',
                       'ParsimonyAssessment',
                       'LiteratureSupportAssessment',
                       'ConditionOverlapAssessment',
                       'GOSpecificityAssessment',
                       'TaxonomicScopeAssessment']} })


class MolecularFunctionDescriptor(Descriptor):
    """
    A descriptor for a molecular function. Extra slots capture common functional nuance without requiring formal post-composition.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://ai4curation.io/ai-gene-review'})

    substrates: Optional[list[Descriptor]] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['MolecularFunctionDescriptor', 'CoreFunction']} })
    products: Optional[list[Descriptor]] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['MolecularFunctionDescriptor']} })
    cofactors: Optional[list[Descriptor]] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['MolecularFunctionDescriptor']} })
    targets: Optional[list[Descriptor]] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['MolecularFunctionDescriptor']} })
    cargo: Optional[list[Descriptor]] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['MolecularFunctionDescriptor']} })
    source_location: Optional[CellularComponentDescriptor] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['MolecularFunctionDescriptor']} })
    destination_location: Optional[CellularComponentDescriptor] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['MolecularFunctionDescriptor']} })
    preferred_term: str = Field(default=..., json_schema_extra = { "linkml_meta": {'domain_of': ['Descriptor']} })
    description: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['GeneReview',
                       'AlternativeRecordEvidence',
                       'AlternativeProduct',
                       'GeneModelIssue',
                       'GeneModelComponent',
                       'FunctionalIsoform',
                       'Term',
                       'Descriptor',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModelScenario',
                       'ModuleNode',
                       'GoCamAssociation',
                       'GoCamReview',
                       'ParticipantSelector',
                       'ModuleConnection',
                       'CoreFunction',
                       'Experiment',
                       'RuleReview',
                       'CuratedRule',
                       'PredictionReview']} })
    term: Optional[Term] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['Descriptor', 'ExistingAnnotation', 'AnnotationExtension']} })
    evidence: Optional[list[EvidenceItem]] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['ReferenceProteomeAssessment',
                       'AlternativeRecord',
                       'Descriptor',
                       'ComplexUnit',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModelScenario',
                       'ModuleNode',
                       'ModulePart',
                       'ModuleVariantSet',
                       'ModuleAnnoton',
                       'GoCamAssociation',
                       'GoCamActivityReview',
                       'ParticipantSelector',
                       'ModuleContext',
                       'ModuleConnection',
                       'PaintLoss',
                       'BiologicalUnit',
                       'RuleReviewCorrection']} })
    notes: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['EvidenceItem',
                       'Descriptor',
                       'ComplexUnit',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModuleNode',
                       'Conformance',
                       'ModulePart',
                       'ModuleVariantSet',
                       'ModuleAnnoton',
                       'GoCamAssociation',
                       'Decomposition',
                       'ModuleAssociation',
                       'GoCamReview',
                       'GoCamActivityReview',
                       'ParticipantSelector',
                       'ModuleContext',
                       'ModuleConnection',
                       'BiologicalMeaningAssessment',
                       'BiologicalUnit',
                       'RuleConditionSet',
                       'RuleAnnotationAssessment',
                       'CuratedRule',
                       'CuratedRuleConditionSet',
                       'CuratedRuleCondition',
                       'ReplacedAnnotationSource',
                       'CuratedRuleValidationRun',
                       'ParsimonyAssessment',
                       'LiteratureSupportAssessment',
                       'ConditionOverlapAssessment',
                       'GOSpecificityAssessment',
                       'TaxonomicScopeAssessment']} })


class BiologicalProcessDescriptor(Descriptor):
    """
    A descriptor for a biological process, pathway, reaction, or process-like module grounding.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://ai4curation.io/ai-gene-review'})

    inputs: Optional[list[Descriptor]] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['BiologicalProcessDescriptor']} })
    outputs: Optional[list[Descriptor]] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['BiologicalProcessDescriptor']} })
    occurs_in: Optional[list[Descriptor]] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['BiologicalProcessDescriptor']} })
    starts_with: Optional[Descriptor] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['BiologicalProcessDescriptor']} })
    ends_with: Optional[Descriptor] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['BiologicalProcessDescriptor']} })
    preferred_term: str = Field(default=..., json_schema_extra = { "linkml_meta": {'domain_of': ['Descriptor']} })
    description: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['GeneReview',
                       'AlternativeRecordEvidence',
                       'AlternativeProduct',
                       'GeneModelIssue',
                       'GeneModelComponent',
                       'FunctionalIsoform',
                       'Term',
                       'Descriptor',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModelScenario',
                       'ModuleNode',
                       'GoCamAssociation',
                       'GoCamReview',
                       'ParticipantSelector',
                       'ModuleConnection',
                       'CoreFunction',
                       'Experiment',
                       'RuleReview',
                       'CuratedRule',
                       'PredictionReview']} })
    term: Optional[Term] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['Descriptor', 'ExistingAnnotation', 'AnnotationExtension']} })
    evidence: Optional[list[EvidenceItem]] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['ReferenceProteomeAssessment',
                       'AlternativeRecord',
                       'Descriptor',
                       'ComplexUnit',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModelScenario',
                       'ModuleNode',
                       'ModulePart',
                       'ModuleVariantSet',
                       'ModuleAnnoton',
                       'GoCamAssociation',
                       'GoCamActivityReview',
                       'ParticipantSelector',
                       'ModuleContext',
                       'ModuleConnection',
                       'PaintLoss',
                       'BiologicalUnit',
                       'RuleReviewCorrection']} })
    notes: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['EvidenceItem',
                       'Descriptor',
                       'ComplexUnit',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModuleNode',
                       'Conformance',
                       'ModulePart',
                       'ModuleVariantSet',
                       'ModuleAnnoton',
                       'GoCamAssociation',
                       'Decomposition',
                       'ModuleAssociation',
                       'GoCamReview',
                       'GoCamActivityReview',
                       'ParticipantSelector',
                       'ModuleContext',
                       'ModuleConnection',
                       'BiologicalMeaningAssessment',
                       'BiologicalUnit',
                       'RuleConditionSet',
                       'RuleAnnotationAssessment',
                       'CuratedRule',
                       'CuratedRuleConditionSet',
                       'CuratedRuleCondition',
                       'ReplacedAnnotationSource',
                       'CuratedRuleValidationRun',
                       'ParsimonyAssessment',
                       'LiteratureSupportAssessment',
                       'ConditionOverlapAssessment',
                       'GOSpecificityAssessment',
                       'TaxonomicScopeAssessment']} })


class RelationDescriptor(Descriptor):
    """
    A descriptor for a relation or connection predicate.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://ai4curation.io/ai-gene-review'})

    preferred_term: str = Field(default=..., json_schema_extra = { "linkml_meta": {'domain_of': ['Descriptor']} })
    description: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['GeneReview',
                       'AlternativeRecordEvidence',
                       'AlternativeProduct',
                       'GeneModelIssue',
                       'GeneModelComponent',
                       'FunctionalIsoform',
                       'Term',
                       'Descriptor',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModelScenario',
                       'ModuleNode',
                       'GoCamAssociation',
                       'GoCamReview',
                       'ParticipantSelector',
                       'ModuleConnection',
                       'CoreFunction',
                       'Experiment',
                       'RuleReview',
                       'CuratedRule',
                       'PredictionReview']} })
    term: Optional[Term] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['Descriptor', 'ExistingAnnotation', 'AnnotationExtension']} })
    evidence: Optional[list[EvidenceItem]] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['ReferenceProteomeAssessment',
                       'AlternativeRecord',
                       'Descriptor',
                       'ComplexUnit',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModelScenario',
                       'ModuleNode',
                       'ModulePart',
                       'ModuleVariantSet',
                       'ModuleAnnoton',
                       'GoCamAssociation',
                       'GoCamActivityReview',
                       'ParticipantSelector',
                       'ModuleContext',
                       'ModuleConnection',
                       'PaintLoss',
                       'BiologicalUnit',
                       'RuleReviewCorrection']} })
    notes: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['EvidenceItem',
                       'Descriptor',
                       'ComplexUnit',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModuleNode',
                       'Conformance',
                       'ModulePart',
                       'ModuleVariantSet',
                       'ModuleAnnoton',
                       'GoCamAssociation',
                       'Decomposition',
                       'ModuleAssociation',
                       'GoCamReview',
                       'GoCamActivityReview',
                       'ParticipantSelector',
                       'ModuleContext',
                       'ModuleConnection',
                       'BiologicalMeaningAssessment',
                       'BiologicalUnit',
                       'RuleConditionSet',
                       'RuleAnnotationAssessment',
                       'CuratedRule',
                       'CuratedRuleConditionSet',
                       'CuratedRuleCondition',
                       'ReplacedAnnotationSource',
                       'CuratedRuleValidationRun',
                       'ParsimonyAssessment',
                       'LiteratureSupportAssessment',
                       'ConditionOverlapAssessment',
                       'GOSpecificityAssessment',
                       'TaxonomicScopeAssessment']} })


class ModuleReview(ConfiguredBaseModel):
    """
    Review or curation record for a recursively decomposable biological module. This can describe a pathway, organelle lifecycle, protein complex, molecular function, developmental process, or abstract/evolutionary functional plan.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://ai4curation.io/ai-gene-review', 'tree_root': True})

    id: str = Field(default=..., json_schema_extra = { "linkml_meta": {'domain_of': ['GeneReview',
                       'AlternativeRecord',
                       'AlternativeProduct',
                       'FunctionalIsoform',
                       'Term',
                       'Reference',
                       'ComplexUnit',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModelScenario',
                       'ModuleNode',
                       'ModuleVariantSet',
                       'ModuleAnnoton',
                       'RuleReview',
                       'CuratedRule',
                       'RuleReviewEntry',
                       'PredictionReview']} })
    title: str = Field(default=..., description="""Title of the entity""", json_schema_extra = { "linkml_meta": {'domain_of': ['EvidenceItem',
                       'Reference',
                       'ModuleReview',
                       'ExecutableModel',
                       'GoCamAssociation',
                       'GoCamReview',
                       'CuratedRule'],
         'slot_uri': 'dcterms:title'} })
    description: Optional[str] = Field(default=None, description="""Description of the entity""", json_schema_extra = { "linkml_meta": {'domain_of': ['GeneReview',
                       'AlternativeRecordEvidence',
                       'AlternativeProduct',
                       'GeneModelIssue',
                       'GeneModelComponent',
                       'FunctionalIsoform',
                       'Term',
                       'Descriptor',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModelScenario',
                       'ModuleNode',
                       'GoCamAssociation',
                       'GoCamReview',
                       'ParticipantSelector',
                       'ModuleConnection',
                       'CoreFunction',
                       'Experiment',
                       'RuleReview',
                       'CuratedRule',
                       'PredictionReview'],
         'slot_uri': 'dcterms:description'} })
    references: Optional[list[Reference]] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['GeneReview',
                       'ModuleReview',
                       'GoCamReview',
                       'RuleReview',
                       'CuratedRule',
                       'PredictionReview']} })
    knowledge_gaps: Optional[list[KnowledgeGap]] = Field(default=None, description="""Curated, literature-grounded statements of what is NOT known — applicable at the level of the whole gene, a single existing annotation, a core function, a whole module, or a single module step/node. The inverse of core_functions: everywhere else the schema records what IS known; here it records, with the same evidentiary discipline, what is not. See the Function Knowledge Gaps project (projects/FUNCTION_KNOWLEDGE_GAPS.md).""", json_schema_extra = { "linkml_meta": {'domain_of': ['GeneReview',
                       'ModuleReview',
                       'ModuleNode',
                       'Review',
                       'CoreFunction']} })
    proposed_new_terms: Optional[list[ProposedOntologyTerm]] = Field(default=None, description="""Proposed new ontology terms that should exist but don't. Gene reviews and modules both carry this list. Record a new-term request here rather than only in prose (notes, reasons), so that it can be exported.""", json_schema_extra = { "linkml_meta": {'domain_of': ['GeneReview', 'ModuleReview']} })
    proposed_ontology_changes: Optional[list[ProposedOntologyChange]] = Field(default=None, description="""Proposed changes to ontology terms that already exist - obsoletion, merge, definition or label fix, reparenting, mapping removal. The counterpart of `proposed_new_terms`, which covers only creation. Use this rather than prose when a review concludes that a term itself is wrong, and keep it distinct from `source_defects`, which fix an annotation record that used the wrong term.""", json_schema_extra = { "linkml_meta": {'domain_of': ['GeneReview', 'ModuleReview']} })
    status: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['FullTextRequest',
                       'GeneReview',
                       'ReferenceProteomeAssessment',
                       'GeneModelIssue',
                       'ModuleReview',
                       'Conformance',
                       'GoCamReview',
                       'KnowledgeGap',
                       'RuleReview',
                       'CuratedRule',
                       'PredictionReview']} })
    scope: Optional[ModuleScopeEnum] = Field(default=None, description="""Whether this module is a concrete biological realization or an abstract reusable motif/template. ABSTRACT modules are intentionally gene-free and are not expected to declare representative protein members for every leaf node.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ModuleReview']} })
    module: ModuleNode = Field(default=..., json_schema_extra = { "linkml_meta": {'domain_of': ['ModuleReview', 'ModuleAssociation']} })
    executable_models: Optional[list[ExecutableModel]] = Field(default=None, description="""Executable models (Boolean, kinetic, constraint-based, agent-based) that realize this module, either derived from its own `connections` or associated external models. List a model only once its behaviour has been checked: each entry carries the scenarios it was run under and what the module predicts in each, so the expectation is a regression test on the curated wiring.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ModuleReview']} })
    evidence: Optional[list[EvidenceItem]] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['ReferenceProteomeAssessment',
                       'AlternativeRecord',
                       'Descriptor',
                       'ComplexUnit',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModelScenario',
                       'ModuleNode',
                       'ModulePart',
                       'ModuleVariantSet',
                       'ModuleAnnoton',
                       'GoCamAssociation',
                       'GoCamActivityReview',
                       'ParticipantSelector',
                       'ModuleContext',
                       'ModuleConnection',
                       'PaintLoss',
                       'BiologicalUnit',
                       'RuleReviewCorrection']} })
    notes: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['EvidenceItem',
                       'Descriptor',
                       'ComplexUnit',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModuleNode',
                       'Conformance',
                       'ModulePart',
                       'ModuleVariantSet',
                       'ModuleAnnoton',
                       'GoCamAssociation',
                       'Decomposition',
                       'ModuleAssociation',
                       'GoCamReview',
                       'GoCamActivityReview',
                       'ParticipantSelector',
                       'ModuleContext',
                       'ModuleConnection',
                       'BiologicalMeaningAssessment',
                       'BiologicalUnit',
                       'RuleConditionSet',
                       'RuleAnnotationAssessment',
                       'CuratedRule',
                       'CuratedRuleConditionSet',
                       'CuratedRuleCondition',
                       'ReplacedAnnotationSource',
                       'CuratedRuleValidationRun',
                       'ParsimonyAssessment',
                       'LiteratureSupportAssessment',
                       'ConditionOverlapAssessment',
                       'GOSpecificityAssessment',
                       'TaxonomicScopeAssessment']} })


class LogicExpression(ConfiguredBaseModel):
    """
    A Boolean expression over module element ids, written declaratively as a tree. Exactly one of `element`, `all_of`, `any_of` or `none_of` is set. `none_of: [x]` is NOT x; `none_of: [x, y]` is NOT (x OR y).
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://ai4curation.io/ai-gene-review'})

    element: Optional[str] = Field(default=None, description="""Id of a module node or annoton (a regulator of the element that owns this expression).""", json_schema_extra = { "linkml_meta": {'domain_of': ['LogicExpression', 'ScenarioSetting', 'ModuleAssociation']} })
    all_of: Optional[list[LogicExpression]] = Field(default=None, description="""Conjunction (AND) of the sub-expressions.""", json_schema_extra = { "linkml_meta": {'domain_of': ['LogicExpression']} })
    any_of: Optional[list[LogicExpression]] = Field(default=None, description="""Disjunction (OR) of the sub-expressions.""", json_schema_extra = { "linkml_meta": {'domain_of': ['LogicExpression']} })
    none_of: Optional[list[LogicExpression]] = Field(default=None, description="""Negated disjunction (NOT (a OR b ...)) of the sub-expressions.""", json_schema_extra = { "linkml_meta": {'domain_of': ['LogicExpression']} })


class ExecutableModel(ConfiguredBaseModel):
    """
    An executable model of a module: a Boolean network, kinetic (ODE) model, constraint-based (FBA/genome-scale) model or agent-based model, with the scenarios it has been run under. A model DERIVED_FROM_MODULE is generated from the module's own `connections` (and any `activation_logic`) and is never edited by hand; corrections go into the module. An EXTERNAL model is a published model associated with the module through a reviewed mapping, and is evidence for the module's wiring, not a replacement.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://ai4curation.io/ai-gene-review'})

    id: str = Field(default=..., json_schema_extra = { "linkml_meta": {'domain_of': ['GeneReview',
                       'AlternativeRecord',
                       'AlternativeProduct',
                       'FunctionalIsoform',
                       'Term',
                       'Reference',
                       'ComplexUnit',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModelScenario',
                       'ModuleNode',
                       'ModuleVariantSet',
                       'ModuleAnnoton',
                       'RuleReview',
                       'CuratedRule',
                       'RuleReviewEntry',
                       'PredictionReview']} })
    title: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['EvidenceItem',
                       'Reference',
                       'ModuleReview',
                       'ExecutableModel',
                       'GoCamAssociation',
                       'GoCamReview',
                       'CuratedRule']} })
    model_type: ExecutableModelTypeEnum = Field(default=..., json_schema_extra = { "linkml_meta": {'domain_of': ['ExecutableModel']} })
    derivation: ModelDerivationEnum = Field(default=..., json_schema_extra = { "linkml_meta": {'domain_of': ['ExecutableModel']} })
    description: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['GeneReview',
                       'AlternativeRecordEvidence',
                       'AlternativeProduct',
                       'GeneModelIssue',
                       'GeneModelComponent',
                       'FunctionalIsoform',
                       'Term',
                       'Descriptor',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModelScenario',
                       'ModuleNode',
                       'GoCamAssociation',
                       'GoCamReview',
                       'ParticipantSelector',
                       'ModuleConnection',
                       'CoreFunction',
                       'Experiment',
                       'RuleReview',
                       'CuratedRule',
                       'PredictionReview']} })
    files: Optional[list[str]] = Field(default=None, description="""Repository-relative paths of model files (e.g. an external `.bnet` or SBML snapshot, or a committed export of a derived model).""", json_schema_extra = { "linkml_meta": {'domain_of': ['ExecutableModel']} })
    scenarios: Optional[list[ModelScenario]] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['ExecutableModel']} })
    evidence: Optional[list[EvidenceItem]] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['ReferenceProteomeAssessment',
                       'AlternativeRecord',
                       'Descriptor',
                       'ComplexUnit',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModelScenario',
                       'ModuleNode',
                       'ModulePart',
                       'ModuleVariantSet',
                       'ModuleAnnoton',
                       'GoCamAssociation',
                       'GoCamActivityReview',
                       'ParticipantSelector',
                       'ModuleContext',
                       'ModuleConnection',
                       'PaintLoss',
                       'BiologicalUnit',
                       'RuleReviewCorrection']} })
    notes: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['EvidenceItem',
                       'Descriptor',
                       'ComplexUnit',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModuleNode',
                       'Conformance',
                       'ModulePart',
                       'ModuleVariantSet',
                       'ModuleAnnoton',
                       'GoCamAssociation',
                       'Decomposition',
                       'ModuleAssociation',
                       'GoCamReview',
                       'GoCamActivityReview',
                       'ParticipantSelector',
                       'ModuleContext',
                       'ModuleConnection',
                       'BiologicalMeaningAssessment',
                       'BiologicalUnit',
                       'RuleConditionSet',
                       'RuleAnnotationAssessment',
                       'CuratedRule',
                       'CuratedRuleConditionSet',
                       'CuratedRuleCondition',
                       'ReplacedAnnotationSource',
                       'CuratedRuleValidationRun',
                       'ParsimonyAssessment',
                       'LiteratureSupportAssessment',
                       'ConditionOverlapAssessment',
                       'GOSpecificityAssessment',
                       'TaxonomicScopeAssessment']} })


class ModelScenario(ConfiguredBaseModel):
    """
    A named run of an executable model: which elements are held fixed (a stimulus, a knockout, a constitutively active mutant), which connections are removed (a counterfactual), and the behaviour the curated wiring is expected to produce. For Boolean models the expectation is checked against the asynchronous attractors.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://ai4curation.io/ai-gene-review'})

    id: str = Field(default=..., json_schema_extra = { "linkml_meta": {'domain_of': ['GeneReview',
                       'AlternativeRecord',
                       'AlternativeProduct',
                       'FunctionalIsoform',
                       'Term',
                       'Reference',
                       'ComplexUnit',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModelScenario',
                       'ModuleNode',
                       'ModuleVariantSet',
                       'ModuleAnnoton',
                       'RuleReview',
                       'CuratedRule',
                       'RuleReviewEntry',
                       'PredictionReview']} })
    label: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['Term',
                       'ComplexUnit',
                       'ModelScenario',
                       'ModuleNode',
                       'ModuleVariantSet',
                       'ModuleAnnoton',
                       'RuleCondition',
                       'RuleAnnotationAssessment',
                       'CuratedRuleCondition',
                       'RuleReviewEntry']} })
    description: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['GeneReview',
                       'AlternativeRecordEvidence',
                       'AlternativeProduct',
                       'GeneModelIssue',
                       'GeneModelComponent',
                       'FunctionalIsoform',
                       'Term',
                       'Descriptor',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModelScenario',
                       'ModuleNode',
                       'GoCamAssociation',
                       'GoCamReview',
                       'ParticipantSelector',
                       'ModuleConnection',
                       'CoreFunction',
                       'Experiment',
                       'RuleReview',
                       'CuratedRule',
                       'PredictionReview']} })
    settings: Optional[list[ScenarioSetting]] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['ModelScenario']} })
    removed_connections: Optional[list[ConnectionReference]] = Field(default=None, description="""Connections dropped for this scenario, e.g. to show what the module predicted before a feedback loop was curated in.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ModelScenario']} })
    expected_attractor_kind: Optional[AttractorKindEnum] = Field(default=None, description="""The kind of every attractor the scenario is expected to reach.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ModelScenario']} })
    expected_attractor_count: Optional[int] = Field(default=None, description="""The expected number of attractors (1 = no multistability).""", json_schema_extra = { "linkml_meta": {'domain_of': ['ModelScenario']} })
    expected_active: Optional[list[str]] = Field(default=None, description="""Elements expected to be active in every state of every attractor (for Boolean models) or reached/populated by agents (for agent-based models).""", json_schema_extra = { "linkml_meta": {'domain_of': ['ModelScenario']} })
    expected_inactive: Optional[list[str]] = Field(default=None, description="""Elements expected to be inactive in every state of every attractor (for Boolean models) or unpopulated by agents (for agent-based models).""", json_schema_extra = { "linkml_meta": {'domain_of': ['ModelScenario']} })
    expected_oscillating: Optional[list[str]] = Field(default=None, description="""Elements expected to change value within an attractor.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ModelScenario']} })
    expected_outcome_order: Optional[list[str]] = Field(default=None, description="""For quantitative or agent-based models, an ordered list of elements from highest to lowest terminal occupancy or output level (e.g., [e1, e2] asserts final_count[e1] > final_count[e2]).""", json_schema_extra = { "linkml_meta": {'domain_of': ['ModelScenario']} })
    evidence: Optional[list[EvidenceItem]] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['ReferenceProteomeAssessment',
                       'AlternativeRecord',
                       'Descriptor',
                       'ComplexUnit',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModelScenario',
                       'ModuleNode',
                       'ModulePart',
                       'ModuleVariantSet',
                       'ModuleAnnoton',
                       'GoCamAssociation',
                       'GoCamActivityReview',
                       'ParticipantSelector',
                       'ModuleContext',
                       'ModuleConnection',
                       'PaintLoss',
                       'BiologicalUnit',
                       'RuleReviewCorrection']} })


class ScenarioSetting(ConfiguredBaseModel):
    """
    An element held at a fixed value for a scenario.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://ai4curation.io/ai-gene-review'})

    element: str = Field(default=..., json_schema_extra = { "linkml_meta": {'domain_of': ['LogicExpression', 'ScenarioSetting', 'ModuleAssociation']} })
    active: bool = Field(default=..., json_schema_extra = { "linkml_meta": {'domain_of': ['ScenarioSetting']} })


class ConnectionReference(ConfiguredBaseModel):
    """
    A reference to a module connection by its endpoints.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://ai4curation.io/ai-gene-review'})

    source: str = Field(default=..., json_schema_extra = { "linkml_meta": {'domain_of': ['ConnectionReference', 'ModuleConnection', 'RuleReviewEntry']} })
    target: str = Field(default=..., json_schema_extra = { "linkml_meta": {'domain_of': ['ConnectionReference', 'ModuleConnection', 'ResidueClaim']} })


class ModuleNode(ConfiguredBaseModel):
    """
    A node in a module. Nodes can be recursively decomposed using parts and variant_sets, and may also carry leaf annotons and connections.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://ai4curation.io/ai-gene-review'})

    knowledge_gaps: Optional[list[KnowledgeGap]] = Field(default=None, description="""Curated, literature-grounded statements of what is NOT known — applicable at the level of the whole gene, a single existing annotation, a core function, a whole module, or a single module step/node. The inverse of core_functions: everywhere else the schema records what IS known; here it records, with the same evidentiary discipline, what is not. See the Function Knowledge Gaps project (projects/FUNCTION_KNOWLEDGE_GAPS.md).""", json_schema_extra = { "linkml_meta": {'domain_of': ['GeneReview',
                       'ModuleReview',
                       'ModuleNode',
                       'Review',
                       'CoreFunction']} })
    id: str = Field(default=..., json_schema_extra = { "linkml_meta": {'domain_of': ['GeneReview',
                       'AlternativeRecord',
                       'AlternativeProduct',
                       'FunctionalIsoform',
                       'Term',
                       'Reference',
                       'ComplexUnit',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModelScenario',
                       'ModuleNode',
                       'ModuleVariantSet',
                       'ModuleAnnoton',
                       'RuleReview',
                       'CuratedRule',
                       'RuleReviewEntry',
                       'PredictionReview']} })
    label: str = Field(default=..., json_schema_extra = { "linkml_meta": {'domain_of': ['Term',
                       'ComplexUnit',
                       'ModelScenario',
                       'ModuleNode',
                       'ModuleVariantSet',
                       'ModuleAnnoton',
                       'RuleCondition',
                       'RuleAnnotationAssessment',
                       'CuratedRuleCondition',
                       'RuleReviewEntry']} })
    module_type: Optional[ModuleTypeEnum] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['ModuleNode']} })
    description: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['GeneReview',
                       'AlternativeRecordEvidence',
                       'AlternativeProduct',
                       'GeneModelIssue',
                       'GeneModelComponent',
                       'FunctionalIsoform',
                       'Term',
                       'Descriptor',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModelScenario',
                       'ModuleNode',
                       'GoCamAssociation',
                       'GoCamReview',
                       'ParticipantSelector',
                       'ModuleConnection',
                       'CoreFunction',
                       'Experiment',
                       'RuleReview',
                       'CuratedRule',
                       'PredictionReview']} })
    intentionally_ungrounded: Optional[bool] = Field(default=None, description="""Whether this terminal node intentionally represents a distributed or open-ended role that cannot be grounded to a single representative protein without misrepresenting the module. Set this only on leaf nodes whose abstract participant selector is part of the biological model, not a placeholder awaiting curation.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ModuleNode']} })
    concepts: Optional[list[Descriptor]] = Field(default=None, description="""Optional ontology/database grounding for this module node.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ModuleNode']} })
    context: Optional[ModuleContext] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['ModuleNode', 'ModuleConnection']} })
    annotons: Optional[list[ModuleAnnoton]] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['ModuleNode']} })
    parts: Optional[list[ModulePart]] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['ModuleNode']} })
    variant_sets: Optional[list[ModuleVariantSet]] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['ModuleNode']} })
    connections: Optional[list[ModuleConnection]] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['ModuleNode']} })
    conforms_to: Optional[list[Conformance]] = Field(default=None, description="""Reusable template motifs that this node (together with its parts and connections) is an instance of. Conformance is a compositional, bundle-scoped consistency check: a concrete cascade may freely extend its start and end, while an inner sub-bundle node declares that its parts match a generic motif (e.g. the three-tier MAP kinase relay).""", json_schema_extra = { "linkml_meta": {'domain_of': ['ModuleNode']} })
    module_ref: Optional[str] = Field(default=None, description="""Reference to another module that realizes this node, as the stem of a module file in the same directory as the referencing module, with an optional node id after a hash (e.g. \"mitophagy\" or \"mitophagy#atg8_capture\"). This is the same form, resolved the same way, as a conformance template. Unlike conforms_to (instance-of a motif), module_ref is inclusion: the node is a stand-in for the referenced module, so umbrella modules (e.g. organelle lifecycles) can compose existing modules without copying their annotons. A referencing node carries no annotons, parts or variant_sets of its own; it may carry label, description, concepts, context and evidence. For satisfiability the node is satisfied exactly when the referenced module or node is satisfied; mark the enclosing part optional when the referenced module is not required (e.g. a function that some lineages lack). References must resolve and must not form cycles.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ModuleNode']} })
    activation_logic: Optional[LogicExpression] = Field(default=None, description="""Declarative Boolean logic stating when this element is active, as a function of the elements that regulate it through `connections`. Omit it to use the default (active when any activating regulator is active and no inhibiting regulator is; the CaSQ convention). State it only where that default is wrong, e.g. a step that needs ALL of several inputs, or an activator that overrides an inhibitor. Every element named must be the source of a signed connection into this element: an activating connection in a positive position, an inhibiting one inside `none_of`. Every regulator must be used unless it is listed under `omitted_regulators`. Read by the Boolean translator (`ai-gene-review module-to-bnet`), which exports it as the update rule.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ModuleNode', 'ModuleAnnoton']} })
    omitted_regulators: Optional[list[str]] = Field(default=None, description="""Elements with a signed connection into this element that its `activation_logic` deliberately leaves out, typically a modulator that tunes an already-active step rather than switching it on or off, which a Boolean rule cannot express. Listing an omission makes it a stated claim; an unused regulator that is not listed is a validation error. Only meaningful alongside `activation_logic`.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ModuleNode', 'ModuleAnnoton']} })
    gocam_associations: Optional[list[GoCamAssociation]] = Field(default=None, description="""References to production GO-CAM models (or specific activities) that realize this module node as a whole.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ModuleNode', 'ModuleAnnoton', 'Decomposition']} })
    evidence: Optional[list[EvidenceItem]] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['ReferenceProteomeAssessment',
                       'AlternativeRecord',
                       'Descriptor',
                       'ComplexUnit',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModelScenario',
                       'ModuleNode',
                       'ModulePart',
                       'ModuleVariantSet',
                       'ModuleAnnoton',
                       'GoCamAssociation',
                       'GoCamActivityReview',
                       'ParticipantSelector',
                       'ModuleContext',
                       'ModuleConnection',
                       'PaintLoss',
                       'BiologicalUnit',
                       'RuleReviewCorrection']} })
    notes: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['EvidenceItem',
                       'Descriptor',
                       'ComplexUnit',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModuleNode',
                       'Conformance',
                       'ModulePart',
                       'ModuleVariantSet',
                       'ModuleAnnoton',
                       'GoCamAssociation',
                       'Decomposition',
                       'ModuleAssociation',
                       'GoCamReview',
                       'GoCamActivityReview',
                       'ParticipantSelector',
                       'ModuleContext',
                       'ModuleConnection',
                       'BiologicalMeaningAssessment',
                       'BiologicalUnit',
                       'RuleConditionSet',
                       'RuleAnnotationAssessment',
                       'CuratedRule',
                       'CuratedRuleConditionSet',
                       'CuratedRuleCondition',
                       'ReplacedAnnotationSource',
                       'CuratedRuleValidationRun',
                       'ParsimonyAssessment',
                       'LiteratureSupportAssessment',
                       'ConditionOverlapAssessment',
                       'GOSpecificityAssessment',
                       'TaxonomicScopeAssessment']} })


class Conformance(ConfiguredBaseModel):
    """
    Assertion that a module node (together with its parts and connections) is an instance of a reusable template module or motif, optionally recording how it deviates from that template. Modeled after the dismech conforms_to pattern: conformance is a consistency check, not inheritance.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://ai4curation.io/ai-gene-review'})

    template: str = Field(default=..., description="""Reference to the template, as a module path relative to modules/ with an optional node id after a hash (e.g. \"mapk_relay\" or \"mapk_relay#map2k\"). The referenced template defines the required steps, function terms, and connection topology this node must contain.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Conformance']} })
    status: Optional[ConformanceStatusEnum] = Field(default=None, description="""Whether the node matches the template exactly, matches with the noted deviations, or matches the core motif while extending it.""", json_schema_extra = { "linkml_meta": {'domain_of': ['FullTextRequest',
                       'GeneReview',
                       'ReferenceProteomeAssessment',
                       'GeneModelIssue',
                       'ModuleReview',
                       'Conformance',
                       'GoCamReview',
                       'KnowledgeGap',
                       'RuleReview',
                       'CuratedRule',
                       'PredictionReview']} })
    deviations: Optional[list[str]] = Field(default=None, description="""Specific differences from the template (e.g. a missing or merged tier, a substituted function term). Listed deviations are treated as informational rather than errors during conformance QC.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Conformance']} })
    notes: Optional[str] = Field(default=None, description="""Free-text rationale or context for the conformance and any deviations.""", json_schema_extra = { "linkml_meta": {'domain_of': ['EvidenceItem',
                       'Descriptor',
                       'ComplexUnit',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModuleNode',
                       'Conformance',
                       'ModulePart',
                       'ModuleVariantSet',
                       'ModuleAnnoton',
                       'GoCamAssociation',
                       'Decomposition',
                       'ModuleAssociation',
                       'GoCamReview',
                       'GoCamActivityReview',
                       'ParticipantSelector',
                       'ModuleContext',
                       'ModuleConnection',
                       'BiologicalMeaningAssessment',
                       'BiologicalUnit',
                       'RuleConditionSet',
                       'RuleAnnotationAssessment',
                       'CuratedRule',
                       'CuratedRuleConditionSet',
                       'CuratedRuleCondition',
                       'ReplacedAnnotationSource',
                       'CuratedRuleValidationRun',
                       'ParsimonyAssessment',
                       'LiteratureSupportAssessment',
                       'ConditionOverlapAssessment',
                       'GOSpecificityAssessment',
                       'TaxonomicScopeAssessment']} })


class ModulePart(ConfiguredBaseModel):
    """
    A conjunctive part or step of a module node.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://ai4curation.io/ai-gene-review'})

    order: Optional[int] = Field(default=None, description="""Optional display or temporal order. Equal or absent values imply partial ordering only.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ModulePart']} })
    role: Optional[str] = Field(default=None, description="""Curator-supplied role of this part within the parent module.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ComplexUnit', 'ModulePart', 'ResidueClaim']} })
    optional: Optional[bool] = Field(default=None, description="""Whether this part is optional in the parent module.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ModulePart']} })
    node: ModuleNode = Field(default=..., json_schema_extra = { "linkml_meta": {'domain_of': ['ModulePart']} })
    evidence: Optional[list[EvidenceItem]] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['ReferenceProteomeAssessment',
                       'AlternativeRecord',
                       'Descriptor',
                       'ComplexUnit',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModelScenario',
                       'ModuleNode',
                       'ModulePart',
                       'ModuleVariantSet',
                       'ModuleAnnoton',
                       'GoCamAssociation',
                       'GoCamActivityReview',
                       'ParticipantSelector',
                       'ModuleContext',
                       'ModuleConnection',
                       'PaintLoss',
                       'BiologicalUnit',
                       'RuleReviewCorrection']} })
    notes: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['EvidenceItem',
                       'Descriptor',
                       'ComplexUnit',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModuleNode',
                       'Conformance',
                       'ModulePart',
                       'ModuleVariantSet',
                       'ModuleAnnoton',
                       'GoCamAssociation',
                       'Decomposition',
                       'ModuleAssociation',
                       'GoCamReview',
                       'GoCamActivityReview',
                       'ParticipantSelector',
                       'ModuleContext',
                       'ModuleConnection',
                       'BiologicalMeaningAssessment',
                       'BiologicalUnit',
                       'RuleConditionSet',
                       'RuleAnnotationAssessment',
                       'CuratedRule',
                       'CuratedRuleConditionSet',
                       'CuratedRuleCondition',
                       'ReplacedAnnotationSource',
                       'CuratedRuleValidationRun',
                       'ParsimonyAssessment',
                       'LiteratureSupportAssessment',
                       'ConditionOverlapAssessment',
                       'GOSpecificityAssessment',
                       'TaxonomicScopeAssessment']} })


class ModuleVariantSet(ConfiguredBaseModel):
    """
    A set of alternative implementations for a module node or part. Variants may themselves contain parts, annotons, connections, and nested variant sets.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://ai4curation.io/ai-gene-review'})

    id: str = Field(default=..., json_schema_extra = { "linkml_meta": {'domain_of': ['GeneReview',
                       'AlternativeRecord',
                       'AlternativeProduct',
                       'FunctionalIsoform',
                       'Term',
                       'Reference',
                       'ComplexUnit',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModelScenario',
                       'ModuleNode',
                       'ModuleVariantSet',
                       'ModuleAnnoton',
                       'RuleReview',
                       'CuratedRule',
                       'RuleReviewEntry',
                       'PredictionReview']} })
    label: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['Term',
                       'ComplexUnit',
                       'ModelScenario',
                       'ModuleNode',
                       'ModuleVariantSet',
                       'ModuleAnnoton',
                       'RuleCondition',
                       'RuleAnnotationAssessment',
                       'CuratedRuleCondition',
                       'RuleReviewEntry']} })
    axis: Optional[str] = Field(default=None, description="""The dimension along which these variants differ, e.g. taxon, cell type, compartment, route, enzyme family.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ModuleVariantSet']} })
    variant_kind: Optional[VariantKindEnum] = Field(default=None, description="""Which layer of the rule the alternatives belong to: alternative carriers of one required activity (REALIZER), or alternative ways of achieving the step (ROUTE). Gap reports use it to say whether a failure means \"activity required, no known carrier found\" or \"none of the modelled routes is present\". When omitted, the satisfiability engine infers REALIZER if every variant carries the same single molecular function, and otherwise leaves the set unclassified.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ModuleVariantSet']} })
    selection: Optional[VariantSelectionEnum] = Field(default=None, description="""How many variants may be selected in a concrete realization.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ModuleVariantSet']} })
    variants: list[ModuleNode] = Field(default=..., json_schema_extra = { "linkml_meta": {'domain_of': ['ModuleVariantSet']} })
    evidence: Optional[list[EvidenceItem]] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['ReferenceProteomeAssessment',
                       'AlternativeRecord',
                       'Descriptor',
                       'ComplexUnit',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModelScenario',
                       'ModuleNode',
                       'ModulePart',
                       'ModuleVariantSet',
                       'ModuleAnnoton',
                       'GoCamAssociation',
                       'GoCamActivityReview',
                       'ParticipantSelector',
                       'ModuleContext',
                       'ModuleConnection',
                       'PaintLoss',
                       'BiologicalUnit',
                       'RuleReviewCorrection']} })
    notes: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['EvidenceItem',
                       'Descriptor',
                       'ComplexUnit',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModuleNode',
                       'Conformance',
                       'ModulePart',
                       'ModuleVariantSet',
                       'ModuleAnnoton',
                       'GoCamAssociation',
                       'Decomposition',
                       'ModuleAssociation',
                       'GoCamReview',
                       'GoCamActivityReview',
                       'ParticipantSelector',
                       'ModuleContext',
                       'ModuleConnection',
                       'BiologicalMeaningAssessment',
                       'BiologicalUnit',
                       'RuleConditionSet',
                       'RuleAnnotationAssessment',
                       'CuratedRule',
                       'CuratedRuleConditionSet',
                       'CuratedRuleCondition',
                       'ReplacedAnnotationSource',
                       'CuratedRuleValidationRun',
                       'ParsimonyAssessment',
                       'LiteratureSupportAssessment',
                       'ConditionOverlapAssessment',
                       'GOSpecificityAssessment',
                       'TaxonomicScopeAssessment']} })


class ModuleAnnoton(ConfiguredBaseModel):
    """
    A leaf role assertion in a module. The participant may be a concrete gene or an abstract selector, and the function/process/location fields are descriptor holders rather than direct GO annotation exports.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://ai4curation.io/ai-gene-review'})

    id: str = Field(default=..., json_schema_extra = { "linkml_meta": {'domain_of': ['GeneReview',
                       'AlternativeRecord',
                       'AlternativeProduct',
                       'FunctionalIsoform',
                       'Term',
                       'Reference',
                       'ComplexUnit',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModelScenario',
                       'ModuleNode',
                       'ModuleVariantSet',
                       'ModuleAnnoton',
                       'RuleReview',
                       'CuratedRule',
                       'RuleReviewEntry',
                       'PredictionReview']} })
    label: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['Term',
                       'ComplexUnit',
                       'ModelScenario',
                       'ModuleNode',
                       'ModuleVariantSet',
                       'ModuleAnnoton',
                       'RuleCondition',
                       'RuleAnnotationAssessment',
                       'CuratedRuleCondition',
                       'RuleReviewEntry']} })
    participant: Optional[ParticipantSelector] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['ComplexUnit', 'ModuleAnnoton']} })
    function: Optional[MolecularFunctionDescriptor] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['ComplexUnit', 'ModuleAnnoton']} })
    processes: Optional[list[BiologicalProcessDescriptor]] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['ModuleAnnoton']} })
    locations: Optional[list[CellularComponentDescriptor]] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['ModuleAnnoton', 'CoreFunction']} })
    role_description: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['ModuleAnnoton']} })
    activation_logic: Optional[LogicExpression] = Field(default=None, description="""Declarative Boolean logic stating when this element is active, as a function of the elements that regulate it through `connections`. Omit it to use the default (active when any activating regulator is active and no inhibiting regulator is; the CaSQ convention). State it only where that default is wrong, e.g. a step that needs ALL of several inputs, or an activator that overrides an inhibitor. Every element named must be the source of a signed connection into this element: an activating connection in a positive position, an inhibiting one inside `none_of`. Every regulator must be used unless it is listed under `omitted_regulators`. Read by the Boolean translator (`ai-gene-review module-to-bnet`), which exports it as the update rule.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ModuleNode', 'ModuleAnnoton']} })
    omitted_regulators: Optional[list[str]] = Field(default=None, description="""Elements with a signed connection into this element that its `activation_logic` deliberately leaves out, typically a modulator that tunes an already-active step rather than switching it on or off, which a Boolean rule cannot express. Listing an omission makes it a stated claim; an unused regulator that is not listed is a validation error. Only meaningful alongside `activation_logic`.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ModuleNode', 'ModuleAnnoton']} })
    gocam_associations: Optional[list[GoCamAssociation]] = Field(default=None, description="""References to production GO-CAM model activities (annotons) that realize this module annoton. Used to ground an abstract/non-grounded module role in concrete curated causal activity models.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ModuleNode', 'ModuleAnnoton', 'Decomposition']} })
    evidence: Optional[list[EvidenceItem]] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['ReferenceProteomeAssessment',
                       'AlternativeRecord',
                       'Descriptor',
                       'ComplexUnit',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModelScenario',
                       'ModuleNode',
                       'ModulePart',
                       'ModuleVariantSet',
                       'ModuleAnnoton',
                       'GoCamAssociation',
                       'GoCamActivityReview',
                       'ParticipantSelector',
                       'ModuleContext',
                       'ModuleConnection',
                       'PaintLoss',
                       'BiologicalUnit',
                       'RuleReviewCorrection']} })
    notes: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['EvidenceItem',
                       'Descriptor',
                       'ComplexUnit',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModuleNode',
                       'Conformance',
                       'ModulePart',
                       'ModuleVariantSet',
                       'ModuleAnnoton',
                       'GoCamAssociation',
                       'Decomposition',
                       'ModuleAssociation',
                       'GoCamReview',
                       'GoCamActivityReview',
                       'ParticipantSelector',
                       'ModuleContext',
                       'ModuleConnection',
                       'BiologicalMeaningAssessment',
                       'BiologicalUnit',
                       'RuleConditionSet',
                       'RuleAnnotationAssessment',
                       'CuratedRule',
                       'CuratedRuleConditionSet',
                       'CuratedRuleCondition',
                       'ReplacedAnnotationSource',
                       'CuratedRuleValidationRun',
                       'ParsimonyAssessment',
                       'LiteratureSupportAssessment',
                       'ConditionOverlapAssessment',
                       'GOSpecificityAssessment',
                       'TaxonomicScopeAssessment']} })


class GoCamAssociation(ConfiguredBaseModel):
    """
    A reference from a module element to a production GO-CAM (Gene Ontology Causal Activity Model), optionally pinned to a specific activity (annoton) within that model. The referenced model is expected to be cached under gocams/<model_id>/<model_id>-src.yaml.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://ai4curation.io/ai-gene-review'})

    model: str = Field(default=..., description="""GO-CAM model id, e.g. gomodel:568b0f9600000284 (or the bare local id 568b0f9600000284). Matches the cached gocams/<model_id>/ folder.""", json_schema_extra = { "linkml_meta": {'domain_of': ['GoCamAssociation', 'GoCamReview']} })
    activity: Optional[str] = Field(default=None, description="""Optional activity/annoton id within the model that this element corresponds to, e.g. gomodel:568b0f9600000284/57ec3a7e00000079.""", json_schema_extra = { "linkml_meta": {'domain_of': ['GoCamAssociation']} })
    title: Optional[str] = Field(default=None, description="""Cached model title, recorded for human readability.""", json_schema_extra = { "linkml_meta": {'domain_of': ['EvidenceItem',
                       'Reference',
                       'ModuleReview',
                       'ExecutableModel',
                       'GoCamAssociation',
                       'GoCamReview',
                       'CuratedRule']} })
    description: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['GeneReview',
                       'AlternativeRecordEvidence',
                       'AlternativeProduct',
                       'GeneModelIssue',
                       'GeneModelComponent',
                       'FunctionalIsoform',
                       'Term',
                       'Descriptor',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModelScenario',
                       'ModuleNode',
                       'GoCamAssociation',
                       'GoCamReview',
                       'ParticipantSelector',
                       'ModuleConnection',
                       'CoreFunction',
                       'Experiment',
                       'RuleReview',
                       'CuratedRule',
                       'PredictionReview']} })
    evidence: Optional[list[EvidenceItem]] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['ReferenceProteomeAssessment',
                       'AlternativeRecord',
                       'Descriptor',
                       'ComplexUnit',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModelScenario',
                       'ModuleNode',
                       'ModulePart',
                       'ModuleVariantSet',
                       'ModuleAnnoton',
                       'GoCamAssociation',
                       'GoCamActivityReview',
                       'ParticipantSelector',
                       'ModuleContext',
                       'ModuleConnection',
                       'PaintLoss',
                       'BiologicalUnit',
                       'RuleReviewCorrection']} })
    notes: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['EvidenceItem',
                       'Descriptor',
                       'ComplexUnit',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModuleNode',
                       'Conformance',
                       'ModulePart',
                       'ModuleVariantSet',
                       'ModuleAnnoton',
                       'GoCamAssociation',
                       'Decomposition',
                       'ModuleAssociation',
                       'GoCamReview',
                       'GoCamActivityReview',
                       'ParticipantSelector',
                       'ModuleContext',
                       'ModuleConnection',
                       'BiologicalMeaningAssessment',
                       'BiologicalUnit',
                       'RuleConditionSet',
                       'RuleAnnotationAssessment',
                       'CuratedRule',
                       'CuratedRuleConditionSet',
                       'CuratedRuleCondition',
                       'ReplacedAnnotationSource',
                       'CuratedRuleValidationRun',
                       'ParsimonyAssessment',
                       'LiteratureSupportAssessment',
                       'ConditionOverlapAssessment',
                       'GOSpecificityAssessment',
                       'TaxonomicScopeAssessment']} })


class Decomposition(ConfiguredBaseModel):
    """
    Where the context of a decomposed precomposed term (\"X involved in Y\") is represented after a MODIFY to the genus X. At least one slot should be filled. Validation checks that modules and elements resolve under modules/ and that GO-CAM models are cached under gocams/.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://ai4curation.io/ai-gene-review'})

    gocam_associations: Optional[list[GoCamAssociation]] = Field(default=None, description="""Production GO-CAM activities (of this gene or a named ortholog) whose process context realizes Y.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ModuleNode', 'ModuleAnnoton', 'Decomposition']} })
    module_associations: Optional[list[ModuleAssociation]] = Field(default=None, description="""Module elements in which this gene's role in Y is modelled.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Decomposition']} })
    in_core_functions: Optional[bool] = Field(default=None, description="""True when Y is recorded in this review's core_functions (as directly_involved_in of the core function whose activity is X, or that X is part of).""", json_schema_extra = { "linkml_meta": {'domain_of': ['Decomposition']} })
    context_dropped: Optional[bool] = Field(default=None, description="""True when Y is deliberately not carried forward: either the context was itself the over-annotation (the gene does X, but not as part of Y), or it is peripheral context (typically a propagated developmental phenotype) that does not warrant a model and is not a core function. The review reason or notes must say which.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Decomposition']} })
    notes: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['EvidenceItem',
                       'Descriptor',
                       'ComplexUnit',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModuleNode',
                       'Conformance',
                       'ModulePart',
                       'ModuleVariantSet',
                       'ModuleAnnoton',
                       'GoCamAssociation',
                       'Decomposition',
                       'ModuleAssociation',
                       'GoCamReview',
                       'GoCamActivityReview',
                       'ParticipantSelector',
                       'ModuleContext',
                       'ModuleConnection',
                       'BiologicalMeaningAssessment',
                       'BiologicalUnit',
                       'RuleConditionSet',
                       'RuleAnnotationAssessment',
                       'CuratedRule',
                       'CuratedRuleConditionSet',
                       'CuratedRuleCondition',
                       'ReplacedAnnotationSource',
                       'CuratedRuleValidationRun',
                       'ParsimonyAssessment',
                       'LiteratureSupportAssessment',
                       'ConditionOverlapAssessment',
                       'GOSpecificityAssessment',
                       'TaxonomicScopeAssessment']} })


class ModuleAssociation(ConfiguredBaseModel):
    """
    A reference from a gene review to an element of a module under modules/.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://ai4curation.io/ai-gene-review'})

    module: str = Field(default=..., description="""Module file stem, i.e. modules/<module>.yaml.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ModuleReview', 'ModuleAssociation']} })
    element: Optional[str] = Field(default=None, description="""Optional id of a node, part or annoton within the module.""", json_schema_extra = { "linkml_meta": {'domain_of': ['LogicExpression', 'ScenarioSetting', 'ModuleAssociation']} })
    notes: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['EvidenceItem',
                       'Descriptor',
                       'ComplexUnit',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModuleNode',
                       'Conformance',
                       'ModulePart',
                       'ModuleVariantSet',
                       'ModuleAnnoton',
                       'GoCamAssociation',
                       'Decomposition',
                       'ModuleAssociation',
                       'GoCamReview',
                       'GoCamActivityReview',
                       'ParticipantSelector',
                       'ModuleContext',
                       'ModuleConnection',
                       'BiologicalMeaningAssessment',
                       'BiologicalUnit',
                       'RuleConditionSet',
                       'RuleAnnotationAssessment',
                       'CuratedRule',
                       'CuratedRuleConditionSet',
                       'CuratedRuleCondition',
                       'ReplacedAnnotationSource',
                       'CuratedRuleValidationRun',
                       'ParsimonyAssessment',
                       'LiteratureSupportAssessment',
                       'ConditionOverlapAssessment',
                       'GOSpecificityAssessment',
                       'TaxonomicScopeAssessment']} })


class GoCamReview(ConfiguredBaseModel):
    """
    A reviewer's assessment of a cached production GO-CAM model (gocams/<model_id>/<model_id>-src.yaml), recorded alongside it as gocams/<model_id>/<model_id>-review.yaml. Captures a standalone reading of the model, per-activity (annoton) QC against GO-CAM best practice, and the consistency of each activity with the corresponding gene annotation review. Validate standalone with `-C GoCamReview`.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://ai4curation.io/ai-gene-review', 'tree_root': True})

    title: str = Field(default=..., description="""Title of the entity""", json_schema_extra = { "linkml_meta": {'domain_of': ['EvidenceItem',
                       'Reference',
                       'ModuleReview',
                       'ExecutableModel',
                       'GoCamAssociation',
                       'GoCamReview',
                       'CuratedRule'],
         'slot_uri': 'dcterms:title'} })
    description: Optional[str] = Field(default=None, description="""Description of the entity""", json_schema_extra = { "linkml_meta": {'domain_of': ['GeneReview',
                       'AlternativeRecordEvidence',
                       'AlternativeProduct',
                       'GeneModelIssue',
                       'GeneModelComponent',
                       'FunctionalIsoform',
                       'Term',
                       'Descriptor',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModelScenario',
                       'ModuleNode',
                       'GoCamAssociation',
                       'GoCamReview',
                       'ParticipantSelector',
                       'ModuleConnection',
                       'CoreFunction',
                       'Experiment',
                       'RuleReview',
                       'CuratedRule',
                       'PredictionReview'],
         'slot_uri': 'dcterms:description'} })
    references: Optional[list[Reference]] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['GeneReview',
                       'ModuleReview',
                       'GoCamReview',
                       'RuleReview',
                       'CuratedRule',
                       'PredictionReview']} })
    model: str = Field(default=..., description="""GO-CAM model id (gomodel:... or the bare local id) matching the cached gocams/<model_id>/ folder.""", json_schema_extra = { "linkml_meta": {'domain_of': ['GoCamAssociation', 'GoCamReview']} })
    taxon: Optional[str] = Field(default=None, description="""Primary taxon of the model, e.g. NCBITaxon:6239.""", json_schema_extra = { "linkml_meta": {'domain_of': ['GeneReview',
                       'GoCamReview',
                       'ParticipantSelector',
                       'PredictionReview']} })
    summary: Optional[str] = Field(default=None, description="""Reviewer's standalone reading of what the model asserts (the causal story), independent of the curation project.""", json_schema_extra = { "linkml_meta": {'domain_of': ['GoCamReview',
                       'Review',
                       'InterPro2GORedundancy',
                       'PredictionAssessment']} })
    status: Optional[GoCamReviewStatusEnum] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['FullTextRequest',
                       'GeneReview',
                       'ReferenceProteomeAssessment',
                       'GeneModelIssue',
                       'ModuleReview',
                       'Conformance',
                       'GoCamReview',
                       'KnowledgeGap',
                       'RuleReview',
                       'CuratedRule',
                       'PredictionReview']} })
    activity_reviews: Optional[list[GoCamActivityReview]] = Field(default=None, description="""Per-activity (annoton) reviews.""", json_schema_extra = { "linkml_meta": {'domain_of': ['GoCamReview']} })
    notes: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['EvidenceItem',
                       'Descriptor',
                       'ComplexUnit',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModuleNode',
                       'Conformance',
                       'ModulePart',
                       'ModuleVariantSet',
                       'ModuleAnnoton',
                       'GoCamAssociation',
                       'Decomposition',
                       'ModuleAssociation',
                       'GoCamReview',
                       'GoCamActivityReview',
                       'ParticipantSelector',
                       'ModuleContext',
                       'ModuleConnection',
                       'BiologicalMeaningAssessment',
                       'BiologicalUnit',
                       'RuleConditionSet',
                       'RuleAnnotationAssessment',
                       'CuratedRule',
                       'CuratedRuleConditionSet',
                       'CuratedRuleCondition',
                       'ReplacedAnnotationSource',
                       'CuratedRuleValidationRun',
                       'ParsimonyAssessment',
                       'LiteratureSupportAssessment',
                       'ConditionOverlapAssessment',
                       'GOSpecificityAssessment',
                       'TaxonomicScopeAssessment']} })


class GoCamActivityReview(ConfiguredBaseModel):
    """
    Review of a single GO-CAM activity (annoton): the cached gene product / molecular function / process / location, a best-practice QC verdict, and how the activity relates to the gene's annotation review.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://ai4curation.io/ai-gene-review'})

    activity_id: str = Field(default=..., description="""Activity individual id within the model, e.g. gomodel:568b0f9600000284/57ec3a7e00000079.""", json_schema_extra = { "linkml_meta": {'domain_of': ['GoCamActivityReview']} })
    gene_product: Optional[str] = Field(default=None, description="""enabled_by gene product id as cached (e.g. UniProtKB:..., WB:...).""", json_schema_extra = { "linkml_meta": {'domain_of': ['GoCamActivityReview', 'ParticipantSelector']} })
    molecular_function: Optional[str] = Field(default=None, description="""Molecular function GO id of the activity as cached.""", json_schema_extra = { "linkml_meta": {'domain_of': ['GoCamActivityReview', 'CoreFunction']} })
    biological_process: Optional[str] = Field(default=None, description="""part_of biological process GO id as cached, if any.""", json_schema_extra = { "linkml_meta": {'domain_of': ['GoCamActivityReview']} })
    cellular_component: Optional[str] = Field(default=None, description="""occurs_in cellular component GO id as cached, if any.""", json_schema_extra = { "linkml_meta": {'domain_of': ['GoCamActivityReview']} })
    verdict: Optional[GoCamClaimVerdictEnum] = Field(default=None, description="""Overall best-practice/evidence verdict for this activity (mirrors the OK / UNCERTAIN / WRONG forensic-review scale).""", json_schema_extra = { "linkml_meta": {'domain_of': ['GoCamActivityReview']} })
    qc_flags: Optional[list[GoCamQcFlagEnum]] = Field(default=None, description="""Specific GO-CAM best-practice issues observed for this activity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['GoCamActivityReview']} })
    consistency: Optional[GoCamConsistencyEnum] = Field(default=None, description="""How this activity relates to the gene's annotation review (genes/**/<gene>-ai-review.yaml).""", json_schema_extra = { "linkml_meta": {'domain_of': ['GoCamActivityReview']} })
    gene_review: Optional[str] = Field(default=None, description="""Reference to the gene review compared against, e.g. file:human/TP53/TP53-ai-review.yaml.""", json_schema_extra = { "linkml_meta": {'domain_of': ['GoCamActivityReview']} })
    evidence: Optional[list[EvidenceItem]] = Field(default=None, description="""Sources for the verdict. Quotes go here, each beside the source_id it was copied from.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ReferenceProteomeAssessment',
                       'AlternativeRecord',
                       'Descriptor',
                       'ComplexUnit',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModelScenario',
                       'ModuleNode',
                       'ModulePart',
                       'ModuleVariantSet',
                       'ModuleAnnoton',
                       'GoCamAssociation',
                       'GoCamActivityReview',
                       'ParticipantSelector',
                       'ModuleContext',
                       'ModuleConnection',
                       'PaintLoss',
                       'BiologicalUnit',
                       'RuleReviewCorrection']} })
    source_defects: Optional[list[SourceDefect]] = Field(default=None, description="""Defects in the cached GO-CAM model itself (e.g. the activity is enabled_by the wrong gene product), in reportable structured form. See docs/source_defects.md.""", json_schema_extra = { "linkml_meta": {'domain_of': ['FunctionalIsoform',
                       'ReferenceReview',
                       'GoCamActivityReview',
                       'Review',
                       'RuleReview']} })
    notes: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['EvidenceItem',
                       'Descriptor',
                       'ComplexUnit',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModuleNode',
                       'Conformance',
                       'ModulePart',
                       'ModuleVariantSet',
                       'ModuleAnnoton',
                       'GoCamAssociation',
                       'Decomposition',
                       'ModuleAssociation',
                       'GoCamReview',
                       'GoCamActivityReview',
                       'ParticipantSelector',
                       'ModuleContext',
                       'ModuleConnection',
                       'BiologicalMeaningAssessment',
                       'BiologicalUnit',
                       'RuleConditionSet',
                       'RuleAnnotationAssessment',
                       'CuratedRule',
                       'CuratedRuleConditionSet',
                       'CuratedRuleCondition',
                       'ReplacedAnnotationSource',
                       'CuratedRuleValidationRun',
                       'ParsimonyAssessment',
                       'LiteratureSupportAssessment',
                       'ConditionOverlapAssessment',
                       'GOSpecificityAssessment',
                       'TaxonomicScopeAssessment']} })


class ParticipantSelector(ConfiguredBaseModel):
    """
    A selector for a concrete or abstract participant in a module annoton. This can ground to a gene, gene product, complex, family, domain, ortholog, homolog, or any entity satisfying a functional/domain constraint.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://ai4curation.io/ai-gene-review'})

    selector_type: ParticipantSelectorTypeEnum = Field(default=..., json_schema_extra = { "linkml_meta": {'domain_of': ['ParticipantSelector']} })
    gene: Optional[GeneDescriptor] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['ParticipantSelector']} })
    gene_product: Optional[GeneProductDescriptor] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['GoCamActivityReview', 'ParticipantSelector']} })
    protein_complex: Optional[ProteinComplexDescriptor] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['ParticipantSelector']} })
    family: Optional[FamilyDescriptor] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['ParticipantSelector']} })
    domain: Optional[DomainDescriptor] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['ParticipantSelector']} })
    homolog_of: Optional[GeneDescriptor] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['ParticipantSelector']} })
    ortholog_of: Optional[GeneDescriptor] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['ParticipantSelector']} })
    required_function: Optional[MolecularFunctionDescriptor] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['ParticipantSelector']} })
    required_domain: Optional[DomainDescriptor] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['ParticipantSelector']} })
    taxon: Optional[TaxonDescriptor] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['GeneReview',
                       'GoCamReview',
                       'ParticipantSelector',
                       'PredictionReview']} })
    description: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['GeneReview',
                       'AlternativeRecordEvidence',
                       'AlternativeProduct',
                       'GeneModelIssue',
                       'GeneModelComponent',
                       'FunctionalIsoform',
                       'Term',
                       'Descriptor',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModelScenario',
                       'ModuleNode',
                       'GoCamAssociation',
                       'GoCamReview',
                       'ParticipantSelector',
                       'ModuleConnection',
                       'CoreFunction',
                       'Experiment',
                       'RuleReview',
                       'CuratedRule',
                       'PredictionReview']} })
    evidence: Optional[list[EvidenceItem]] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['ReferenceProteomeAssessment',
                       'AlternativeRecord',
                       'Descriptor',
                       'ComplexUnit',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModelScenario',
                       'ModuleNode',
                       'ModulePart',
                       'ModuleVariantSet',
                       'ModuleAnnoton',
                       'GoCamAssociation',
                       'GoCamActivityReview',
                       'ParticipantSelector',
                       'ModuleContext',
                       'ModuleConnection',
                       'PaintLoss',
                       'BiologicalUnit',
                       'RuleReviewCorrection']} })
    notes: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['EvidenceItem',
                       'Descriptor',
                       'ComplexUnit',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModuleNode',
                       'Conformance',
                       'ModulePart',
                       'ModuleVariantSet',
                       'ModuleAnnoton',
                       'GoCamAssociation',
                       'Decomposition',
                       'ModuleAssociation',
                       'GoCamReview',
                       'GoCamActivityReview',
                       'ParticipantSelector',
                       'ModuleContext',
                       'ModuleConnection',
                       'BiologicalMeaningAssessment',
                       'BiologicalUnit',
                       'RuleConditionSet',
                       'RuleAnnotationAssessment',
                       'CuratedRule',
                       'CuratedRuleConditionSet',
                       'CuratedRuleCondition',
                       'ReplacedAnnotationSource',
                       'CuratedRuleValidationRun',
                       'ParsimonyAssessment',
                       'LiteratureSupportAssessment',
                       'ConditionOverlapAssessment',
                       'GOSpecificityAssessment',
                       'TaxonomicScopeAssessment']} })


class ModuleContext(ConfiguredBaseModel):
    """
    Context that applies to a module node, variant, annoton, or connection.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://ai4curation.io/ai-gene-review'})

    taxa: Optional[list[TaxonDescriptor]] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['ModuleContext']} })
    cell_types: Optional[list[CellTypeDescriptor]] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['ModuleContext']} })
    anatomical_locations: Optional[list[AnatomicalEntityDescriptor]] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['ModuleContext', 'CoreFunction']} })
    developmental_stages: Optional[list[DevelopmentalStageDescriptor]] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['ModuleContext']} })
    cellular_components: Optional[list[CellularComponentDescriptor]] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['ModuleContext']} })
    conditions: Optional[list[Descriptor]] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['ModuleContext', 'RuleConditionSet', 'CuratedRuleConditionSet']} })
    evidence: Optional[list[EvidenceItem]] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['ReferenceProteomeAssessment',
                       'AlternativeRecord',
                       'Descriptor',
                       'ComplexUnit',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModelScenario',
                       'ModuleNode',
                       'ModulePart',
                       'ModuleVariantSet',
                       'ModuleAnnoton',
                       'GoCamAssociation',
                       'GoCamActivityReview',
                       'ParticipantSelector',
                       'ModuleContext',
                       'ModuleConnection',
                       'PaintLoss',
                       'BiologicalUnit',
                       'RuleReviewCorrection']} })
    notes: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['EvidenceItem',
                       'Descriptor',
                       'ComplexUnit',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModuleNode',
                       'Conformance',
                       'ModulePart',
                       'ModuleVariantSet',
                       'ModuleAnnoton',
                       'GoCamAssociation',
                       'Decomposition',
                       'ModuleAssociation',
                       'GoCamReview',
                       'GoCamActivityReview',
                       'ParticipantSelector',
                       'ModuleContext',
                       'ModuleConnection',
                       'BiologicalMeaningAssessment',
                       'BiologicalUnit',
                       'RuleConditionSet',
                       'RuleAnnotationAssessment',
                       'CuratedRule',
                       'CuratedRuleConditionSet',
                       'CuratedRuleCondition',
                       'ReplacedAnnotationSource',
                       'CuratedRuleValidationRun',
                       'ParsimonyAssessment',
                       'LiteratureSupportAssessment',
                       'ConditionOverlapAssessment',
                       'GOSpecificityAssessment',
                       'TaxonomicScopeAssessment']} })


class ModuleConnection(ConfiguredBaseModel):
    """
    A connection between module nodes, annotons, or other named elements. Source and target are IDs scoped to the module document.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://ai4curation.io/ai-gene-review'})

    source: str = Field(default=..., json_schema_extra = { "linkml_meta": {'domain_of': ['ConnectionReference', 'ModuleConnection', 'RuleReviewEntry']} })
    target: str = Field(default=..., json_schema_extra = { "linkml_meta": {'domain_of': ['ConnectionReference', 'ModuleConnection', 'ResidueClaim']} })
    connection_type: Optional[ModuleConnectionTypeEnum] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['ModuleConnection']} })
    predicate: Optional[RelationDescriptor] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['ProposedOntologyChange',
                       'ModuleConnection',
                       'AnnotationExtension',
                       'TermMapping']} })
    description: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['GeneReview',
                       'AlternativeRecordEvidence',
                       'AlternativeProduct',
                       'GeneModelIssue',
                       'GeneModelComponent',
                       'FunctionalIsoform',
                       'Term',
                       'Descriptor',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModelScenario',
                       'ModuleNode',
                       'GoCamAssociation',
                       'GoCamReview',
                       'ParticipantSelector',
                       'ModuleConnection',
                       'CoreFunction',
                       'Experiment',
                       'RuleReview',
                       'CuratedRule',
                       'PredictionReview']} })
    context: Optional[ModuleContext] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['ModuleNode', 'ModuleConnection']} })
    evidence: Optional[list[EvidenceItem]] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['ReferenceProteomeAssessment',
                       'AlternativeRecord',
                       'Descriptor',
                       'ComplexUnit',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModelScenario',
                       'ModuleNode',
                       'ModulePart',
                       'ModuleVariantSet',
                       'ModuleAnnoton',
                       'GoCamAssociation',
                       'GoCamActivityReview',
                       'ParticipantSelector',
                       'ModuleContext',
                       'ModuleConnection',
                       'PaintLoss',
                       'BiologicalUnit',
                       'RuleReviewCorrection']} })
    chaining_status: Optional[ChainingStatusEnum] = Field(default=None, description="""Curator adjudication of reaction continuity across this connection: whether the upstream reaction's product is the downstream reaction's substrate. This is an explicit override for the (advisory, non-blocking) automated chaining check, so a known gap can be acknowledged rather than re-reported each run. Leave unset to let the automated check report its finding.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ModuleConnection']} })
    chaining_note: Optional[str] = Field(default=None, description="""Free-text explanation for the chaining_status, e.g. why a break is a genuine knowledge gap, or which GO/RHEA mapping is missing.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ModuleConnection']} })
    notes: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['EvidenceItem',
                       'Descriptor',
                       'ComplexUnit',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModuleNode',
                       'Conformance',
                       'ModulePart',
                       'ModuleVariantSet',
                       'ModuleAnnoton',
                       'GoCamAssociation',
                       'Decomposition',
                       'ModuleAssociation',
                       'GoCamReview',
                       'GoCamActivityReview',
                       'ParticipantSelector',
                       'ModuleContext',
                       'ModuleConnection',
                       'BiologicalMeaningAssessment',
                       'BiologicalUnit',
                       'RuleConditionSet',
                       'RuleAnnotationAssessment',
                       'CuratedRule',
                       'CuratedRuleConditionSet',
                       'CuratedRuleCondition',
                       'ReplacedAnnotationSource',
                       'CuratedRuleValidationRun',
                       'ParsimonyAssessment',
                       'LiteratureSupportAssessment',
                       'ConditionOverlapAssessment',
                       'GOSpecificityAssessment',
                       'TaxonomicScopeAssessment']} })


class ExistingAnnotation(ConfiguredBaseModel):
    """
    An existing annotation from the GO database, plus a review of the annotation.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://ai4curation.io/ai-gene-review'})

    term: Optional[Term] = Field(default=None, description="""Term to be annotated""", json_schema_extra = { "linkml_meta": {'domain_of': ['Descriptor', 'ExistingAnnotation', 'AnnotationExtension']} })
    qualifier: Optional[AnnotationQualifierEnum] = Field(default=None, description="""The GO annotation qualifier specifying the relationship between the gene product and the term. For MF annotations, distinguishes 'enables' (gene product has the activity independently) from 'contributes_to' (gene product contributes to a complex's activity but does not have the activity alone). For BP, distinguishes 'involved_in', 'acts_upstream_of', etc. For CC, distinguishes 'located_in', 'part_of', 'is_active_in', 'colocalizes_with'.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ExistingAnnotation']} })
    extensions: Optional[list[AnnotationExtension]] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['ExistingAnnotation']} })
    negated: Optional[bool] = Field(default=None, description="""Whether the term is negated""", json_schema_extra = { "linkml_meta": {'domain_of': ['ExistingAnnotation', 'RuleCondition', 'CuratedRuleCondition']} })
    evidence_type: EvidenceType = Field(default=..., description="""Source GO evidence code (e.g., IDA, IBA, ISS, TAS), or an explicitly supported ECO identifier when the source supplies no GO shorthand.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ExistingAnnotation']} })
    original_reference_id: Optional[str] = Field(default=None, description="""ID of the original source reference, preserved as supplied by GOA/UniProt. Curate identifier replacements in references.reference_review.replacement and cite the actual evidence source in review.supported_by; do not rewrite this provenance.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ExistingAnnotation']} })
    retired: Optional[bool] = Field(default=None, description="""Whether the annotation is retired or replaced""", json_schema_extra = { "linkml_meta": {'domain_of': ['ExistingAnnotation']} })
    isoform: Optional[str] = Field(default=None, description="""UniProt isoform identifier (e.g., \"P19544-1\" for WT1 isoform 1). Only populated when the annotation is specific to a particular isoform rather than the canonical protein sequence. Note that just because an experiment used a particular isoform doesn't mean the annotation is isoform-specific - it may apply to all isoforms. Use this field only when there is clear evidence the annotation is isoform-specific.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ExistingAnnotation']} })
    supporting_entities: Optional[list[str]] = Field(default=None, description="""IDs of the supporting entities""", json_schema_extra = { "linkml_meta": {'domain_of': ['ExistingAnnotation']} })
    review: Optional[Review] = Field(default=None, description="""Review of the gene""", json_schema_extra = { "linkml_meta": {'domain_of': ['ExistingAnnotation', 'PredictedAnnotation'],
         'recommended': True} })


class Review(ConfiguredBaseModel):
    """
    A review of an existing annotation.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://ai4curation.io/ai-gene-review',
         'rules': [{'postconditions': {'slot_conditions': {'proposed_replacement_terms': {'name': 'proposed_replacement_terms',
                                                                                          'required': True}}},
                    'preconditions': {'slot_conditions': {'action': {'equals_string': 'MODIFY',
                                                                     'name': 'action'}}}}]})

    summary: Optional[str] = Field(default=None, description="""Summary of the review""", json_schema_extra = { "linkml_meta": {'domain_of': ['GoCamReview',
                       'Review',
                       'InterPro2GORedundancy',
                       'PredictionAssessment'],
         'recommended': True} })
    action: ActionEnum = Field(default=..., description="""Action to be taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Review', 'RuleReview']} })
    reason: Optional[str] = Field(default=None, description="""Reason for the action""", json_schema_extra = { "linkml_meta": {'domain_of': ['FullTextRequest',
                       'ReferenceProteomeAssessment',
                       'AlternativeRecord',
                       'ReferenceReplacement',
                       'Review',
                       'ConsistencyException'],
         'recommended': True} })
    proposed_replacement_terms: Optional[list[Term]] = Field(default=None, description="""If the action is MODIFY, then this is a list of proposed replacement terms""", json_schema_extra = { "linkml_meta": {'comments': ['note there is a separate rule that this is required IF the '
                      'action is MODIFY'],
         'domain_of': ['Review']} })
    decomposed_into: Optional[Decomposition] = Field(default=None, description="""For a MODIFY that decomposes a precomposed \"X involved in Y\" term to X, where the context Y is now represented: production GO-CAM activities, module elements, this review's core_functions, or a deliberate decision not to carry it. There is intentionally no annotation-extension form: X plus part_of(Y) restates the retired class, whereas GO asks for the context to be captured in a model. See projects/INVOLVED_IN_PRECOMPOSITION.md.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Review']} })
    additional_reference_ids: Optional[list[str]] = Field(default=None, description="""IDs of the references""", json_schema_extra = { "linkml_meta": {'domain_of': ['Review']} })
    supported_by: Optional[list[SupportingTextInReference]] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['AlternativeRecordEvidence',
                       'GeneModelIssue',
                       'ProposedOntologyChange',
                       'SourceDefect',
                       'FindingReview',
                       'Review',
                       'CoreFunction',
                       'ProposedOntologyTerm',
                       'RuleReview',
                       'RuleReviewCorrection',
                       'RuleAnnotationAssessment',
                       'CuratedRule',
                       'ParsimonyAssessment',
                       'LiteratureSupportAssessment',
                       'ConditionOverlapAssessment',
                       'GOSpecificityAssessment',
                       'TaxonomicScopeAssessment',
                       'PredictionAssessment'],
         'recommended': True} })
    knowledge_gaps: Optional[list[KnowledgeGap]] = Field(default=None, description="""Curated, literature-grounded statements of what is NOT known — applicable at the level of the whole gene, a single existing annotation, a core function, a whole module, or a single module step/node. The inverse of core_functions: everywhere else the schema records what IS known; here it records, with the same evidentiary discipline, what is not. See the Function Knowledge Gaps project (projects/FUNCTION_KNOWLEDGE_GAPS.md).""", json_schema_extra = { "linkml_meta": {'domain_of': ['GeneReview',
                       'ModuleReview',
                       'ModuleNode',
                       'Review',
                       'CoreFunction']} })
    propagation_review: Optional[PropagationReview] = Field(default=None, description="""Mechanical review metadata for annotations whose evidence depends on propagation or inference from source genes, family nodes, orthogroups, or other non-target evidence. Use this to classify source-side vs propagation-side failure modes without duplicating the prose rationale in review.reason.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Review']} })
    consistency_exception: Optional[ConsistencyException] = Field(default=None, description="""Use only on very rare occasions: records why this annotation's action is deliberately allowed to contradict another row's action under the action-consistency rules. See docs/action_consistency.md.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Review']} })
    source_defects: Optional[list[SourceDefect]] = Field(default=None, description="""Defects in the source database's record that this review has identified, recorded in structured form so they can be reported upstream (to TAIR, GOA, UniProt, GO-CAM and so on). Use it when the error lives in the source record rather than in this review, e.g. an annotation or GO-CAM activity attached to the wrong gene product (\"that gene, not this gene\") or keyed to the wrong reference. The review's own action still says what this repository does with the claim. See docs/source_defects.md.""", json_schema_extra = { "linkml_meta": {'domain_of': ['FunctionalIsoform',
                       'ReferenceReview',
                       'GoCamActivityReview',
                       'Review',
                       'RuleReview']} })
    nd_case: Optional[NoDataCaseEnum] = Field(default=None, description="""For an ND (No biological Data available) row only: why there is no data for this gene product in this aspect. It records which case of the ND taxonomy applies (projects/NO_DATA.md) and determines the expected action. An ND row that follows the evidence-code guideline (no literature on this gene product, in this species, identifies a function in that aspect) is ACCEPT; STALE and ONTOLOGY_BLOCKED are the cases where it is not. TRUE_GAP and EXISTENCE rows should be paired with a BIOLOGY knowledge gap whose dark_aspect matches the ND aspect.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Review']} })


class ConsistencyException(ConfiguredBaseModel):
    """
    A deliberate, documented exception to the action-consistency rules (src/ai_gene_review/schema/action_consistency.yaml) for this annotation. For very rare cases where two rows' actions look contradictory but both are right, e.g. a positive and a NOT annotation to the same term that reflect genuinely different biological contexts. Conflicts involving this row are still reported, at INFO with the reason, and an exception that no longer matches any conflict is flagged.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://ai4curation.io/ai-gene-review'})

    reason: str = Field(default=..., description="""Why the apparent contradiction is correct.""", json_schema_extra = { "linkml_meta": {'domain_of': ['FullTextRequest',
                       'ReferenceProteomeAssessment',
                       'AlternativeRecord',
                       'ReferenceReplacement',
                       'Review',
                       'ConsistencyException']} })


class PropagationReview(ConfiguredBaseModel):
    """
    Structured, mechanical assessment of a propagated or inferred annotation. The detailed biological rationale remains in review.reason; this object records the reusable taxonomy and optional per-source-gene/node comments.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://ai4curation.io/ai-gene-review'})

    root_cause: PropagationRootCauseEnum = Field(default=..., description="""Where the issue lies, or that no issue was found: source annotation, propagation decision, term scoping, circular/redundant evidence, or no propagation failure.""", json_schema_extra = { "linkml_meta": {'domain_of': ['PropagationReview']} })
    failure_modes: Optional[list[PropagationFailureModeEnum]] = Field(default=None, description="""Biological shape of the propagation issue. Multiple values are allowed when a case combines, for example, paralog transfer and functional divergence.""", json_schema_extra = { "linkml_meta": {'domain_of': ['PropagationReview']} })
    source_entities: Optional[list[PropagationSource]] = Field(default=None, description="""Source genes, gene products, PANTHER nodes, family nodes, or other source entities inspected for the propagated annotation.""", json_schema_extra = { "linkml_meta": {'domain_of': ['PropagationReview']} })
    residue_claims: Optional[list[ResidueClaim]] = Field(default=None, description="""Machine-checkable form of a residue-level argument, e.g. \"this protein lost the catalytic cysteine\". Optional and additive: the vast majority of existing reviews state such arguments only in review.reason prose, and those are grandfathered, never invalidated. Supply this whenever a NEW review rests on residue gain, loss, or retention, so a validator can resolve the claim against the actual sequences and contradict it.
This exists because the argument is cheap to assert and hard to check. A survey of 17 \"lacks the catalytic residue\" claims in this repo found 4 where the site was fully intact -- CASP12 (truncated instead), LPA (activation junction), AZIN1 (lost substrate contacts, kept the catalytic Cys) and HSPA13 (a different domain). Each conclusion happened to survive for another reason, so nothing caught the faulty mechanism.""", json_schema_extra = { "linkml_meta": {'domain_of': ['PropagationReview']} })
    residue_claims_not_applicable: Optional[str] = Field(default=None, description="""Why this annotation's argument cannot be expressed as a residue claim, for cases that are genuinely not point-residue questions -- capping versus severing (CAPG), holdase versus foldase (CRYAA), or a whole domain absent rather than residues substituted (MEFV, RAD51C). Recording the reason keeps the escape valve honest rather than silent.""", json_schema_extra = { "linkml_meta": {'domain_of': ['PropagationReview']} })
    paint_losses: Optional[list[PaintLoss]] = Field(default=None, description="""PAINT losses (IRD or IKR) that now block this annotation's term on the gene's lineage. An IRD produces no leaf annotation, so a cached GOA file can still carry an IBA that a newer IRD has withdrawn; this records that fact, and whether the review agrees with the loss, in a form that can be queried and checked against the family's paint.tsv. `just paint-losses <org> <GENE>` lists the candidates.""", json_schema_extra = { "linkml_meta": {'domain_of': ['PropagationReview']} })


class PaintLoss(ConfiguredBaseModel):
    """
    A PAINT loss on the gene's PANTHER lineage that blocks the annotated term, and the review's judgement of it.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://ai4curation.io/ai-gene-review'})

    node_id: str = Field(default=..., description="""The PANTHER node carrying the IRD or IKR.""", json_schema_extra = { "linkml_meta": {'domain_of': ['PaintLoss']} })
    evidence: PaintLossEvidenceEnum = Field(default=..., json_schema_extra = { "linkml_meta": {'domain_of': ['ReferenceProteomeAssessment',
                       'AlternativeRecord',
                       'Descriptor',
                       'ComplexUnit',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModelScenario',
                       'ModuleNode',
                       'ModulePart',
                       'ModuleVariantSet',
                       'ModuleAnnoton',
                       'GoCamAssociation',
                       'GoCamActivityReview',
                       'ParticipantSelector',
                       'ModuleContext',
                       'ModuleConnection',
                       'PaintLoss',
                       'BiologicalUnit',
                       'RuleReviewCorrection']} })
    date: Optional[str] = Field(default=None, description="""The loss row's date in PAINT IBD.gaf (YYYYMMDD).""", json_schema_extra = { "linkml_meta": {'domain_of': ['PaintLoss', 'RuleReviewCorrection']} })
    agreement: PaintLossAgreementEnum = Field(default=..., description="""Whether this review's evidence supports the loss for this gene.""", json_schema_extra = { "linkml_meta": {'domain_of': ['PaintLoss']} })
    argument: Optional[str] = Field(default=None, description="""For a loss the review disputes (CONTRADICTED or TOO_BROAD), the case to put to PAINT curators, with its citations and the scope of the clade. Used in the IRD_EVIDENCE PAINT report in place of the row's reason.""", json_schema_extra = { "linkml_meta": {'domain_of': ['PaintLoss']} })
    suggestion: Optional[str] = Field(default=None, description="""The change to propose to PAINT for a disputed loss (for example \"Retract the IRD for GO:0031265 only\").""", json_schema_extra = { "linkml_meta": {'domain_of': ['PaintLoss']} })

    @field_validator('node_id')
    def pattern_node_id(cls, v):
        pattern=re.compile(r"^PANTHER:PTN[0-9]+$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.match(element):
                    err_msg = f"Invalid node_id format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.match(v):
            err_msg = f"Invalid node_id format: {v}"
            raise ValueError(err_msg)
        return v

    @field_validator('date')
    def pattern_date(cls, v):
        pattern=re.compile(r"^[0-9]{8}$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.match(element):
                    err_msg = f"Invalid date format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.match(v):
            err_msg = f"Invalid date format: {v}"
            raise ValueError(err_msg)
        return v


class ResidueClaim(ConfiguredBaseModel):
    """
    A claim that a specific position in THIS gene's protein does or does not carry the residue an anchor protein has at the corresponding position.
    Both sides carry an explicit position and residue, which is what makes the claim checkable without an alignment: the anchor and target residues are each resolved directly against their own sequences. The alignment is only needed to confirm the two positions genuinely correspond, so a claim remains partially verifiable even when no alignment is pinned.
    Positions are always in each protein's own native numbering, never an alignment column -- columns shift when PANTHER re-releases a family, and a stale column still resolves, to the wrong residue.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://ai4curation.io/ai-gene-review'})

    claim_type: ResidueClaimEnum = Field(default=..., description="""Whether the target lost, retained, or substituted the residue.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ResidueClaim']} })
    site_ref: Optional[str] = Field(default=None, description="""Optional reference to a curated family-level residue site, as ``<family_id>#<site_id>`` (e.g. PANTHER:PTHR11022#zn_triad). When given, the validator additionally checks that the site exists in that family review and that the anchor position is one the site declares -- which is what stops a gene review and a family review drifting apart.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ResidueClaim']} })
    anchor: ResiduePosition = Field(default=..., description="""The comparator: a protein known to have the functional residue, and where.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ResidueClaim']} })
    target: Optional[ResiduePosition] = Field(default=None, description="""The corresponding position in this gene's own protein. Omit only when the region is unalignable, in which case say so in comment; a missing target is weaker evidence than a stated substitution.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ConnectionReference', 'ModuleConnection', 'ResidueClaim']} })
    role: Optional[str] = Field(default=None, description="""Mechanistic role of the anchor residue (e.g. \"metal ligand\", \"nucleophile\").""", json_schema_extra = { "linkml_meta": {'domain_of': ['ComplexUnit', 'ModulePart', 'ResidueClaim']} })
    method: ResidueClaimMethodEnum = Field(default=..., description="""How the correspondence between anchor and target positions was established.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ResidueClaim']} })
    alignment_release: Optional[str] = Field(default=None, description="""Version of the alignment *resource* the correspondence was taken from, when one exists -- e.g. \"PANTHER 19.0\" or \"Pfam 37.0\". A tool name or a script path is not a release and does not belong here; put that in comment.
Omit it for an alignment computed ad hoc. That is not a gap: the claim states both positions and both residues, so the alignment is only how the correspondence was *discovered*, while the evidence is the two sequence lookups the validator performs. Pinning matters for a shared resource whose coordinates can shift under you, not for a one-off computation.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ResidueClaim']} })
    comment: Optional[str] = Field(default=None, description="""Short note, e.g. why the target position is absent rather than substituted.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ResidueClaim', 'PropagationSource']} })

    @field_validator('site_ref')
    def pattern_site_ref(cls, v):
        pattern=re.compile(r"^PANTHER:PTHR[0-9]{5}#[a-z0-9_]+$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.match(element):
                    err_msg = f"Invalid site_ref format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.match(v):
            err_msg = f"Invalid site_ref format: {v}"
            raise ValueError(err_msg)
        return v


class ResiduePosition(ConfiguredBaseModel):
    """
    A single residue in a named protein, in that protein's own numbering.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://ai4curation.io/ai-gene-review'})

    accession: str = Field(default=..., description="""UniProt CURIE, e.g. UniProtKB:Q96PD5.""", json_schema_extra = { "linkml_meta": {'domain_of': ['GeneModelComponent', 'ResiduePosition']} })
    position: int = Field(default=..., description="""1-based position in this protein's own sequence.""", ge=1, json_schema_extra = { "linkml_meta": {'domain_of': ['ResiduePosition']} })
    residue: str = Field(default=..., description="""Single-letter residue expected at that position. U and O are permitted for selenocysteine and pyrrolysine -- a catalytic position can legitimately be selenocysteine, as in SEPHS2.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ResiduePosition']} })
    sequence_version: Optional[int] = Field(default=None, description="""UniProt sequence version (the SV in a P49903.2 style citation) the position was read against. Record it: an amino-acid sequence is not immutable. SEPHS2 is already on sequence version 3, and a corrected or re-chosen canonical sequence shifts every downstream position, so an unversioned claim can go silently wrong -- or worse, keep passing against a different residue that happens to match.
The validator compares this against the current record and, when they differ, says so explicitly rather than letting a stale claim look verified.""", ge=1, json_schema_extra = { "linkml_meta": {'domain_of': ['ResiduePosition']} })

    @field_validator('residue')
    def pattern_residue(cls, v):
        pattern=re.compile(r"^[ACDEFGHIKLMNPQRSTVWYUO]$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.match(element):
                    err_msg = f"Invalid residue format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.match(v):
            err_msg = f"Invalid residue format: {v}"
            raise ValueError(err_msg)
        return v


class ResidueMapping(ConfiguredBaseModel):
    """
    One residue named in a source, recorded in the sequence whose numbering the source used, and optionally the same residue in the displayed UniProt sequence of this gene. Each side is a ResiduePosition, so the validator can confirm both residues and that they are the same amino acid.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://ai4curation.io/ai-gene-review'})

    as_reported: ResiduePosition = Field(default=..., description="""The residue as the source numbers it, in the sequence that numbering refers to, e.g. UniProtKB:Q9UJF2-2 (a UniProt isoform) or an unreviewed UniProtKB accession when the isoform is not in the reviewed entry.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ResidueMapping']} })
    canonical: Optional[ResiduePosition] = Field(default=None, description="""The same residue in the displayed sequence of this review's entry (the review's own id). Omit when as_reported already is the displayed sequence, or when the residue has no counterpart there.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ResidueMapping']} })
    note: Optional[str] = Field(default=None, description="""How the mapping was established, or why canonical is absent.""", json_schema_extra = { "linkml_meta": {'domain_of': ['FullTextRequest', 'ResidueMapping']} })


class PropagationSource(ConfiguredBaseModel):
    """
    A source entity considered while reviewing an inferred annotation. This is intentionally compact: use comment for source-specific caveats, not for restating the whole review rationale.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://ai4curation.io/ai-gene-review'})

    source_id: str = Field(default=..., description="""Identifier for the source entity, e.g. UniProtKB:P03950, MGI:MGI:104579, PANTHER:PTN002745520, or a GO_REF/source label when no gene product identifier is available.""", json_schema_extra = { "linkml_meta": {'domain_of': ['EvidenceItem', 'PropagationSource', 'ReplacedAnnotationSource']} })
    source_label: Optional[str] = Field(default=None, description="""Human-readable source label, such as a gene symbol or node label.""", json_schema_extra = { "linkml_meta": {'domain_of': ['PropagationSource']} })
    source_status: Optional[PropagationSourceStatusEnum] = Field(default=None, description="""Mechanical status of this source with respect to the target annotation.""", json_schema_extra = { "linkml_meta": {'domain_of': ['PropagationSource']} })
    comment: Optional[str] = Field(default=None, description="""Short source-specific comment, e.g. \"human ANG supports angiogenesis, but mouse Ang2/Angrp is non-angiogenic\" or \"seed is inferred-only\".""", json_schema_extra = { "linkml_meta": {'domain_of': ['ResidueClaim', 'PropagationSource']} })


class CoreFunction(ConfiguredBaseModel):
    """
    A core function is a GO-CAM-like annotation of the core evolved functions of a gene. This is a synthesis of the reviewed core annotations, brought together into a unified GO-CAM-like representation.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://ai4curation.io/ai-gene-review',
         'slot_usage': {'description': {'name': 'description', 'recommended': True}}})

    knowledge_gaps: Optional[list[KnowledgeGap]] = Field(default=None, description="""Curated, literature-grounded statements of what is NOT known — applicable at the level of the whole gene, a single existing annotation, a core function, a whole module, or a single module step/node. The inverse of core_functions: everywhere else the schema records what IS known; here it records, with the same evidentiary discipline, what is not. See the Function Knowledge Gaps project (projects/FUNCTION_KNOWLEDGE_GAPS.md).""", json_schema_extra = { "linkml_meta": {'domain_of': ['GeneReview',
                       'ModuleReview',
                       'ModuleNode',
                       'Review',
                       'CoreFunction']} })
    description: Optional[str] = Field(default=None, description="""Description of the core function""", json_schema_extra = { "linkml_meta": {'domain_of': ['GeneReview',
                       'AlternativeRecordEvidence',
                       'AlternativeProduct',
                       'GeneModelIssue',
                       'GeneModelComponent',
                       'FunctionalIsoform',
                       'Term',
                       'Descriptor',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModelScenario',
                       'ModuleNode',
                       'GoCamAssociation',
                       'GoCamReview',
                       'ParticipantSelector',
                       'ModuleConnection',
                       'CoreFunction',
                       'Experiment',
                       'RuleReview',
                       'CuratedRule',
                       'PredictionReview'],
         'recommended': True} })
    supported_by: Optional[list[SupportingTextInReference]] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['AlternativeRecordEvidence',
                       'GeneModelIssue',
                       'ProposedOntologyChange',
                       'SourceDefect',
                       'FindingReview',
                       'Review',
                       'CoreFunction',
                       'ProposedOntologyTerm',
                       'RuleReview',
                       'RuleReviewCorrection',
                       'RuleAnnotationAssessment',
                       'CuratedRule',
                       'ParsimonyAssessment',
                       'LiteratureSupportAssessment',
                       'ConditionOverlapAssessment',
                       'GOSpecificityAssessment',
                       'TaxonomicScopeAssessment',
                       'PredictionAssessment']} })
    molecular_function: Optional[Term] = Field(default=None, description="""The molecular function this gene product enables (i.e., has the activity independently). For complex subunits that contribute to but don't independently have a complex-level activity, use contributes_to_molecular_function instead and put a subunit-specific MF here (e.g., structural constituent of ribosome, electron transfer activity).""", json_schema_extra = { "linkml_meta": {'bindings': [{'binds_value_of': 'id',
                       'obligation_level': 'REQUIRED',
                       'range': 'GOMolecularActivityEnum'}],
         'domain_of': ['GoCamActivityReview', 'CoreFunction']} })
    proposed_molecular_function: Optional[str] = Field(default=None, description="""The core activity when GO has no term for it yet: the proposed_name of an entry in this review's top-level proposed_new_terms. Use it instead of putting an obsolete or ill-fitting GO id in molecular_function (e.g. in-situ holdase chaperones after GO:0051082 was obsoleted with no replacement). When GO creates the term, move its id to molecular_function and drop this.""", json_schema_extra = { "linkml_meta": {'domain_of': ['CoreFunction']} })
    contributes_to_molecular_function: Optional[Term] = Field(default=None, description="""A molecular function that this gene product contributes to as part of a complex, but does not independently enable. Used for accessory/structural subunits of multi-protein complexes (e.g., an accessory subunit of Complex I contributes_to NADH dehydrogenase activity but does not have that activity on its own). The molecular_function slot should then contain the subunit-specific activity (e.g., structural molecule activity).""", json_schema_extra = { "linkml_meta": {'bindings': [{'binds_value_of': 'id',
                       'obligation_level': 'REQUIRED',
                       'range': 'GOMolecularActivityEnum'}],
         'domain_of': ['CoreFunction']} })
    directly_involved_in: Optional[list[Term]] = Field(default=None, json_schema_extra = { "linkml_meta": {'bindings': [{'binds_value_of': 'id',
                       'obligation_level': 'REQUIRED',
                       'range': 'GOBiologicalProcessEnum'}],
         'domain_of': ['CoreFunction']} })
    locations: Optional[list[Term]] = Field(default=None, description="""Cellular anatomical entities (e.g. membranes, nucleus, cytosol, organelle parts) or virion components (e.g. virion membrane, for a viral protein) where the gene product functions: descendants of GO:0110165 or GO:0044423, per GORULE:0000061. Do NOT use this for protein-containing complexes (GO:0032991 and its descendants) — record complex membership in in_complex instead.""", json_schema_extra = { "linkml_meta": {'bindings': [{'binds_value_of': 'id',
                       'obligation_level': 'REQUIRED',
                       'range': 'GOCellularLocationEnum'}],
         'domain_of': ['ModuleAnnoton', 'CoreFunction']} })
    anatomical_locations: Optional[list[Term]] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['ModuleContext', 'CoreFunction']} })
    substrates: Optional[list[Term]] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['MolecularFunctionDescriptor', 'CoreFunction']} })
    in_complex: Optional[Term] = Field(default=None, description="""The protein-containing complex (GO:0032991 descendant) that this gene product is an active unit of. Use this — not locations — for complex membership (e.g. ribosome, spliceosome, EMC, signal peptidase complex).""", json_schema_extra = { "linkml_meta": {'bindings': [{'binds_value_of': 'id',
                       'obligation_level': 'REQUIRED',
                       'range': 'GOProteinContainingComplexEnum'}],
         'domain_of': ['CoreFunction']} })


class AnnotationExtension(ConfiguredBaseModel):
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://ai4curation.io/ai-gene-review',
         'slot_usage': {'predicate': {'bindings': [{'binds_value_of': 'id',
                                                    'obligation_level': 'REQUIRED',
                                                    'range': 'ROTermEnum'}],
                                      'name': 'predicate'}}})

    predicate: str = Field(default=..., description="""Predicate of the extension""", json_schema_extra = { "linkml_meta": {'bindings': [{'binds_value_of': 'id',
                       'obligation_level': 'REQUIRED',
                       'range': 'ROTermEnum'}],
         'domain_of': ['ProposedOntologyChange',
                       'ModuleConnection',
                       'AnnotationExtension',
                       'TermMapping'],
         'slot_uri': 'rdf:predicate'} })
    term: Optional[Term] = Field(default=None, description="""Term to be annotated""", json_schema_extra = { "linkml_meta": {'domain_of': ['Descriptor', 'ExistingAnnotation', 'AnnotationExtension']} })


class TermMapping(ConfiguredBaseModel):
    """
    A mapping between the proposed term and an equivalent term in another ontology
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://ai4curation.io/ai-gene-review'})

    predicate: str = Field(default=..., description="""Mapping predicate (e.g., 'skos:exactMatch', 'skos:closeMatch', 'skos:broadMatch', 'skos:narrowMatch')""", json_schema_extra = { "linkml_meta": {'domain_of': ['ProposedOntologyChange',
                       'ModuleConnection',
                       'AnnotationExtension',
                       'TermMapping']} })
    target_term: Term = Field(default=..., description="""The target term in another ontology""", json_schema_extra = { "linkml_meta": {'domain_of': ['TermMapping']} })


class ProposedOntologyTerm(ConfiguredBaseModel):
    """
    A proposed new ontology term that should exist but doesn't currently
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://ai4curation.io/ai-gene-review'})

    proposed_name: str = Field(default=..., description="""Proposed name for the new term""", json_schema_extra = { "linkml_meta": {'domain_of': ['ProposedOntologyTerm']} })
    proposed_definition: str = Field(default=..., description="""Proposed definition for the new term""", json_schema_extra = { "linkml_meta": {'domain_of': ['ProposedOntologyTerm']} })
    justification: Optional[str] = Field(default=None, description="""Justification for why this term is needed""", json_schema_extra = { "linkml_meta": {'domain_of': ['ProposedOntologyChange', 'ProposedOntologyTerm']} })
    proposed_parent: Optional[Term] = Field(default=None, description="""Proposed parent term in the ontology hierarchy""", json_schema_extra = { "linkml_meta": {'domain_of': ['ProposedOntologyTerm']} })
    proposed_mappings: Optional[list[TermMapping]] = Field(default=None, description="""Proposed mappings to equivalent terms in other ontologies""", json_schema_extra = { "linkml_meta": {'domain_of': ['ProposedOntologyTerm']} })
    supported_by: Optional[list[SupportingTextInReference]] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['AlternativeRecordEvidence',
                       'GeneModelIssue',
                       'ProposedOntologyChange',
                       'SourceDefect',
                       'FindingReview',
                       'Review',
                       'CoreFunction',
                       'ProposedOntologyTerm',
                       'RuleReview',
                       'RuleReviewCorrection',
                       'RuleAnnotationAssessment',
                       'CuratedRule',
                       'ParsimonyAssessment',
                       'LiteratureSupportAssessment',
                       'ConditionOverlapAssessment',
                       'GOSpecificityAssessment',
                       'TaxonomicScopeAssessment',
                       'PredictionAssessment']} })


class KnowledgeGap(ConfiguredBaseModel):
    """
    A curated, literature-grounded statement of what is NOT known about a gene product, core function, module, or step — its molecular activity, mechanism, partner(s), localization, or biological role. A knowledge gap is a reviewer judgment reached by reading the primary literature, NOT a pattern in the annotations: a heavily annotated gene can hide a gaping mechanistic hole, and a sparsely annotated one can be perfectly understood and merely under-curated. Each gap is a small, defensible scholarly object with the same evidentiary discipline used for positive claims. See projects/FUNCTION_KNOWLEDGE_GAPS.md for the methodology and worked exemplars.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://ai4curation.io/ai-gene-review'})

    gap_statement: str = Field(default=..., description="""The specific unknown, stated precisely. Not \"role unclear\" but e.g. \"the direct substrate / the catalytic activity / the essential partner is undetermined\".""", json_schema_extra = { "linkml_meta": {'domain_of': ['KnowledgeGap']} })
    boundary: Optional[str] = Field(default=None, description="""What IS firmly established, so the gap is sharply delimited. The edge of current knowledge against which the gap is defined.""", json_schema_extra = { "linkml_meta": {'domain_of': ['KnowledgeGap'], 'recommended': True} })
    gap_kind: Optional[list[KnowledgeGapKindEnum]] = Field(default=None, description="""The kind(s) of ignorance — biology, curation, and/or ontology — which determines who can resolve it. Multiple values denote a blend (e.g. a biology gap with an ontology shadow).""", json_schema_extra = { "linkml_meta": {'domain_of': ['KnowledgeGap'], 'recommended': True} })
    dark_aspect: Optional[KnowledgeGapAspectEnum] = Field(default=None, description="""Which GO aspect (or pattern) is dark for this gap. Most \"dark\" genes are not uniformly dark.""", json_schema_extra = { "linkml_meta": {'domain_of': ['KnowledgeGap']} })
    status: Optional[KnowledgeGapStatusEnum] = Field(default=None, description="""Lifecycle status of the gap, tracking progress toward resolution.""", json_schema_extra = { "linkml_meta": {'domain_of': ['FullTextRequest',
                       'GeneReview',
                       'ReferenceProteomeAssessment',
                       'GeneModelIssue',
                       'ModuleReview',
                       'Conformance',
                       'GoCamReview',
                       'KnowledgeGap',
                       'RuleReview',
                       'CuratedRule',
                       'PredictionReview']} })
    significance: Optional[str] = Field(default=None, description="""Why closing this gap matters.""", json_schema_extra = { "linkml_meta": {'domain_of': ['KnowledgeGap']} })
    resolution: Optional[str] = Field(default=None, description="""What would resolve the gap — the experiment, ontology term, or curation action. For ONTOLOGY gaps, pair with proposed_terms (or the gene's top-level proposed_new_terms).""", json_schema_extra = { "linkml_meta": {'domain_of': ['KnowledgeGap']} })
    provenance: Optional[list[SupportingTextInReference]] = Field(default=None, description="""Evidence that the unknown is REAL and not merely uncurated — ideally the field's own admissions of ignorance (\"remains to be determined\", \"the precise role is unknown\"). The supporting_text is a verbatim substring of the cited reference and is checked by the reference validator exactly like supported_by. When the only available source is a DOI-only paper or a local analysis, anchor provenance to that reference_id (e.g. a file: path).""", json_schema_extra = { "linkml_meta": {'domain_of': ['KnowledgeGap'], 'recommended': True} })
    proposed_terms: Optional[list[ProposedOntologyTerm]] = Field(default=None, description="""For ONTOLOGY gaps, the new ontology term(s) that would let the knowledge be expressed (e.g. \"structural constituent of complex X\"). May elaborate the gene's top-level proposed_new_terms.""", json_schema_extra = { "linkml_meta": {'domain_of': ['KnowledgeGap']} })


class Experiment(ConfiguredBaseModel):
    """
    A suggested experiment to answer a question about the gene
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://ai4curation.io/ai-gene-review'})

    hypothesis: Optional[str] = Field(default=None, description="""Hypothesis to be investigated""", json_schema_extra = { "linkml_meta": {'domain_of': ['Experiment'], 'recommended': True} })
    description: str = Field(default=..., description="""Detailed description of the experiment to be performed""", json_schema_extra = { "linkml_meta": {'domain_of': ['GeneReview',
                       'AlternativeRecordEvidence',
                       'AlternativeProduct',
                       'GeneModelIssue',
                       'GeneModelComponent',
                       'FunctionalIsoform',
                       'Term',
                       'Descriptor',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModelScenario',
                       'ModuleNode',
                       'GoCamAssociation',
                       'GoCamReview',
                       'ParticipantSelector',
                       'ModuleConnection',
                       'CoreFunction',
                       'Experiment',
                       'RuleReview',
                       'CuratedRule',
                       'PredictionReview']} })
    experiment_type: Optional[str] = Field(default=None, description="""Type of experiment or assay to answer the question""", json_schema_extra = { "linkml_meta": {'domain_of': ['Experiment']} })


class Question(ConfiguredBaseModel):
    """
    A question to be answered about the gene
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://ai4curation.io/ai-gene-review'})

    question: str = Field(default=..., description="""Question to be answered""", json_schema_extra = { "linkml_meta": {'domain_of': ['Question']} })
    experts: Optional[list[str]] = Field(default=None, description="""Experts to answer the question. These should be drawn from the authors of relevant publications already referenced. If no suitable experts are available, it's OK to leave this as an empty list!""", json_schema_extra = { "linkml_meta": {'domain_of': ['Question']} })


class RuleReview(ConfiguredBaseModel):
    """
    A review of a UniProt annotation rule (ARBA or UniRule). Each review covers ONE rule and assesses its quality, literature support, and biological appropriateness.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://ai4curation.io/ai-gene-review',
         'slot_usage': {'id': {'description': 'The rule ID (e.g., ARBA00026249, '
                                              'UR000000070)',
                               'name': 'id'}}})

    id: str = Field(default=..., description="""The rule ID (e.g., ARBA00026249, UR000000070)""", json_schema_extra = { "linkml_meta": {'domain_of': ['GeneReview',
                       'AlternativeRecord',
                       'AlternativeProduct',
                       'FunctionalIsoform',
                       'Term',
                       'Reference',
                       'ComplexUnit',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModelScenario',
                       'ModuleNode',
                       'ModuleVariantSet',
                       'ModuleAnnoton',
                       'RuleReview',
                       'CuratedRule',
                       'RuleReviewEntry',
                       'PredictionReview']} })
    description: Optional[str] = Field(default=None, description="""Description of the entity""", json_schema_extra = { "linkml_meta": {'domain_of': ['GeneReview',
                       'AlternativeRecordEvidence',
                       'AlternativeProduct',
                       'GeneModelIssue',
                       'GeneModelComponent',
                       'FunctionalIsoform',
                       'Term',
                       'Descriptor',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModelScenario',
                       'ModuleNode',
                       'GoCamAssociation',
                       'GoCamReview',
                       'ParticipantSelector',
                       'ModuleConnection',
                       'CoreFunction',
                       'Experiment',
                       'RuleReview',
                       'CuratedRule',
                       'PredictionReview'],
         'slot_uri': 'dcterms:description'} })
    references: Optional[list[Reference]] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['GeneReview',
                       'ModuleReview',
                       'GoCamReview',
                       'RuleReview',
                       'CuratedRule',
                       'PredictionReview']} })
    status: Optional[RuleReviewStatusEnum] = Field(default=None, description="""Status of the rule review""", json_schema_extra = { "linkml_meta": {'domain_of': ['FullTextRequest',
                       'GeneReview',
                       'ReferenceProteomeAssessment',
                       'GeneModelIssue',
                       'ModuleReview',
                       'Conformance',
                       'GoCamReview',
                       'KnowledgeGap',
                       'RuleReview',
                       'CuratedRule',
                       'PredictionReview']} })
    rule_type: RuleTypeEnum = Field(default=..., description="""Type of rule (ARBA or UniRule)""", json_schema_extra = { "linkml_meta": {'domain_of': ['RuleReview']} })
    rule: EmbeddedRule = Field(default=..., description="""The embedded rule being reviewed""", json_schema_extra = { "linkml_meta": {'domain_of': ['RuleReview']} })
    review_summary: Optional[str] = Field(default=None, description="""Overall summary of the review findings""", json_schema_extra = { "linkml_meta": {'domain_of': ['RuleReview']} })
    action: RuleActionEnum = Field(default=..., description="""Recommended action for this rule""", json_schema_extra = { "linkml_meta": {'domain_of': ['Review', 'RuleReview']} })
    action_rationale: Optional[str] = Field(default=None, description="""Rationale for the recommended action""", json_schema_extra = { "linkml_meta": {'domain_of': ['RuleReview']} })
    suggested_modifications: Optional[list[str]] = Field(default=None, description="""Specific modifications suggested if action is MODIFY""", json_schema_extra = { "linkml_meta": {'domain_of': ['RuleReview']} })
    parsimony: Optional[ParsimonyAssessment] = Field(default=None, description="""Assessment of rule parsimony (simplicity vs complexity)""", json_schema_extra = { "linkml_meta": {'domain_of': ['RuleReview']} })
    literature_support: Optional[LiteratureSupportAssessment] = Field(default=None, description="""Assessment of literature support for the rule""", json_schema_extra = { "linkml_meta": {'domain_of': ['RuleReview']} })
    condition_overlap: Optional[ConditionOverlapAssessment] = Field(default=None, description="""Assessment of overlap between rule conditions""", json_schema_extra = { "linkml_meta": {'domain_of': ['RuleReview']} })
    go_specificity: Optional[GOSpecificityAssessment] = Field(default=None, description="""Assessment of GO term specificity""", json_schema_extra = { "linkml_meta": {'domain_of': ['RuleReview']} })
    taxonomic_scope: Optional[TaxonomicScopeAssessment] = Field(default=None, description="""Assessment of taxonomic restriction appropriateness""", json_schema_extra = { "linkml_meta": {'domain_of': ['RuleReview']} })
    annotation_assessments: Optional[list[RuleAnnotationAssessment]] = Field(default=None, description="""Per-consequent assessments: one entry for each GO term, protein name, EC number or catalytic activity the rule assigns, recording whether it is correct for the proteins the rule matches, with example proteins. This is the structured record of a rule problem, for example a naming rule whose conditions also match a paralog with a different function.""", json_schema_extra = { "linkml_meta": {'domain_of': ['RuleReview']} })
    confidence: Optional[float] = Field(default=None, description="""Confidence that the recommended action is right (0.0 to 1.0). It is confidence in the verdict, never confidence in the rule: a DEPRECATE at 0.95 means \"almost certainly should be retired\". A verdict the reviewer holds below 0.5 should be UNDECIDED instead.""", ge=0.0, le=1.0, json_schema_extra = { "linkml_meta": {'domain_of': ['ProposedOntologyChange', 'SourceDefect', 'RuleReview']} })
    supported_by: Optional[list[SupportingTextInReference]] = Field(default=None, description="""Supporting text from literature for this review""", json_schema_extra = { "linkml_meta": {'domain_of': ['AlternativeRecordEvidence',
                       'GeneModelIssue',
                       'ProposedOntologyChange',
                       'SourceDefect',
                       'FindingReview',
                       'Review',
                       'CoreFunction',
                       'ProposedOntologyTerm',
                       'RuleReview',
                       'RuleReviewCorrection',
                       'RuleAnnotationAssessment',
                       'CuratedRule',
                       'ParsimonyAssessment',
                       'LiteratureSupportAssessment',
                       'ConditionOverlapAssessment',
                       'GOSpecificityAssessment',
                       'TaxonomicScopeAssessment',
                       'PredictionAssessment']} })
    biological_meaning: Optional[BiologicalMeaningAssessment] = Field(default=None, description="""Whether the rule is a sensible biological statement: do its condition sets pick out recognisable biological units, and is the consequent the most informative true statement about them? This is judged separately from accuracy (annotation_assessments): a rule can be true for every protein it matches and still say almost nothing.""", json_schema_extra = { "linkml_meta": {'domain_of': ['RuleReview']} })
    biological_units: Optional[list[BiologicalUnit]] = Field(default=None, description="""The biological units (families, complexes, pathway steps) the condition sets resolve into, each with the most informative term that is true of it. This is the evidence for biological_meaning, and the plan for a SPLIT.""", json_schema_extra = { "linkml_meta": {'domain_of': ['RuleReview']} })
    corrections: Optional[list[RuleReviewCorrection]] = Field(default=None, description="""Claims an earlier version of this review made that a later check showed to be wrong, each with the evidence that refuted it. The wrong claim is removed from the review's prose and recorded here, so that review errors stay countable and can become test cases.""", json_schema_extra = { "linkml_meta": {'domain_of': ['RuleReview']} })
    source_defects: Optional[list[SourceDefect]] = Field(default=None, description="""Defects found, while reviewing the rule, in an annotation record the review cites as a receipt (for example a curated GOA row whose reference looks mis-keyed), in reportable structured form. Set `record` to the row (subject, term, evidence code, reference). A defect of the rule itself is the review's verdict, not a source defect. See docs/source_defects.md.""", json_schema_extra = { "linkml_meta": {'domain_of': ['FunctionalIsoform',
                       'ReferenceReview',
                       'GoCamActivityReview',
                       'Review',
                       'RuleReview']} })


class BiologicalMeaningAssessment(ConfiguredBaseModel):
    """
    Rule-level judgement of biological meaning, with the measurements it rests on.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://ai4curation.io/ai-gene-review'})

    assessment: RuleMeaningEnum = Field(default=..., description="""The judgement""", json_schema_extra = { "linkml_meta": {'domain_of': ['BiologicalMeaningAssessment',
                       'RuleAnnotationAssessment',
                       'ParsimonyAssessment',
                       'LiteratureSupportAssessment',
                       'ConditionOverlapAssessment',
                       'GOSpecificityAssessment',
                       'TaxonomicScopeAssessment',
                       'PredictionAssessment']} })
    notes: Optional[str] = Field(default=None, description="""Reasoning, naming the units and terms in biological_units""", json_schema_extra = { "linkml_meta": {'domain_of': ['EvidenceItem',
                       'Descriptor',
                       'ComplexUnit',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModuleNode',
                       'Conformance',
                       'ModulePart',
                       'ModuleVariantSet',
                       'ModuleAnnoton',
                       'GoCamAssociation',
                       'Decomposition',
                       'ModuleAssociation',
                       'GoCamReview',
                       'GoCamActivityReview',
                       'ParticipantSelector',
                       'ModuleContext',
                       'ModuleConnection',
                       'BiologicalMeaningAssessment',
                       'BiologicalUnit',
                       'RuleConditionSet',
                       'RuleAnnotationAssessment',
                       'CuratedRule',
                       'CuratedRuleConditionSet',
                       'CuratedRuleCondition',
                       'ReplacedAnnotationSource',
                       'CuratedRuleValidationRun',
                       'ParsimonyAssessment',
                       'LiteratureSupportAssessment',
                       'ConditionOverlapAssessment',
                       'GOSpecificityAssessment',
                       'TaxonomicScopeAssessment']} })
    consequent_descendant_count: Optional[int] = Field(default=None, description="""Number of is_a/part_of descendants of the consequent GO term, as a measure of how general it is (projects/ARBA_REVIEW/rule_redundancy.tsv go_descendants, or QuickGO). The project treats more than 200 as very general.""", ge=0, json_schema_extra = { "linkml_meta": {'domain_of': ['BiologicalMeaningAssessment']} })
    sets_covered_by_more_specific_rule: Optional[int] = Field(default=None, description="""Number of this rule's condition sets that a rule asserting a more specific term also matches (rule_redundancy.tsv covered_sets). UniProt keeps only the most specific ARBA term on a protein, so a covered set emits nothing.""", ge=0, json_schema_extra = { "linkml_meta": {'domain_of': ['BiologicalMeaningAssessment']} })
    covering_terms: Optional[list[str]] = Field(default=None, description="""GO ids of the more specific terms that cover sets of this rule""", json_schema_extra = { "linkml_meta": {'domain_of': ['BiologicalMeaningAssessment']} })
    sets_examined_for_meaning: Optional[int] = Field(default=None, description="""How many condition sets were assigned to a biological unit. When this is less than the rule's set count, the judgement is from a sample and notes must say how the sample was taken.""", ge=0, json_schema_extra = { "linkml_meta": {'domain_of': ['BiologicalMeaningAssessment']} })


class BiologicalUnit(ConfiguredBaseModel):
    """
    A recognisable biological unit that one or more condition sets select, with the most informative GO term that is true of it.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://ai4curation.io/ai-gene-review'})

    name: str = Field(default=..., description="""Name of the unit (e.g. \"Dicer\", \"ESCRT-III\", \"PI synthase\")""", json_schema_extra = { "linkml_meta": {'domain_of': ['AlternativeProduct', 'FunctionalIsoform', 'BiologicalUnit']} })
    unit_kind: Optional[BiologicalUnitKindEnum] = Field(default=None, description="""What kind of unit it is""", json_schema_extra = { "linkml_meta": {'domain_of': ['BiologicalUnit']} })
    condition_sets: Optional[list[int]] = Field(default=None, description="""Numbers of the condition sets that select this unit""", json_schema_extra = { "linkml_meta": {'domain_of': ['BiologicalUnit', 'EmbeddedRule', 'CuratedRule']} })
    example_proteins: Optional[list[str]] = Field(default=None, description="""UniProt accessions of members that match those sets""", json_schema_extra = { "linkml_meta": {'domain_of': ['BiologicalUnit']} })
    most_informative_term_id: Optional[str] = Field(default=None, description="""GO id of the most informative term that curated annotation supports for this unit, in the same aspect as the rule's consequent""", json_schema_extra = { "linkml_meta": {'domain_of': ['BiologicalUnit']} })
    most_informative_term_label: Optional[str] = Field(default=None, description="""Official label of that term (checked against the label cache)""", json_schema_extra = { "linkml_meta": {'domain_of': ['BiologicalUnit']} })
    term_relation: Optional[UnitTermRelationEnum] = Field(default=None, description="""How that term relates to the rule's consequent""", json_schema_extra = { "linkml_meta": {'domain_of': ['BiologicalUnit']} })
    evidence: Optional[list[str]] = Field(default=None, description="""Checkable facts: accession, GO id, evidence code and reference for the curated annotation that supports the term on a member""", json_schema_extra = { "linkml_meta": {'domain_of': ['ReferenceProteomeAssessment',
                       'AlternativeRecord',
                       'Descriptor',
                       'ComplexUnit',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModelScenario',
                       'ModuleNode',
                       'ModulePart',
                       'ModuleVariantSet',
                       'ModuleAnnoton',
                       'GoCamAssociation',
                       'GoCamActivityReview',
                       'ParticipantSelector',
                       'ModuleContext',
                       'ModuleConnection',
                       'PaintLoss',
                       'BiologicalUnit',
                       'RuleReviewCorrection']} })
    notes: Optional[str] = Field(default=None, description="""Anything else, e.g. why no better term exists""", json_schema_extra = { "linkml_meta": {'domain_of': ['EvidenceItem',
                       'Descriptor',
                       'ComplexUnit',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModuleNode',
                       'Conformance',
                       'ModulePart',
                       'ModuleVariantSet',
                       'ModuleAnnoton',
                       'GoCamAssociation',
                       'Decomposition',
                       'ModuleAssociation',
                       'GoCamReview',
                       'GoCamActivityReview',
                       'ParticipantSelector',
                       'ModuleContext',
                       'ModuleConnection',
                       'BiologicalMeaningAssessment',
                       'BiologicalUnit',
                       'RuleConditionSet',
                       'RuleAnnotationAssessment',
                       'CuratedRule',
                       'CuratedRuleConditionSet',
                       'CuratedRuleCondition',
                       'ReplacedAnnotationSource',
                       'CuratedRuleValidationRun',
                       'ParsimonyAssessment',
                       'LiteratureSupportAssessment',
                       'ConditionOverlapAssessment',
                       'GOSpecificityAssessment',
                       'TaxonomicScopeAssessment']} })


class RuleReviewCorrection(ConfiguredBaseModel):
    """
    One withdrawn claim of a rule review and what replaced it. A correction is a receipt for a reviewing error: it names the claim, the check that refuted it, and a source a validator or a person can look up.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://ai4curation.io/ai-gene-review'})

    date: Optional[str] = Field(default=None, description="""Date the correction was made (YYYY-MM-DD)""", json_schema_extra = { "linkml_meta": {'domain_of': ['PaintLoss', 'RuleReviewCorrection']} })
    withdrawn_claim: str = Field(default=..., description="""The claim as the earlier review made it (short quote or paraphrase)""", json_schema_extra = { "linkml_meta": {'domain_of': ['RuleReviewCorrection']} })
    correction: str = Field(default=..., description="""What the check showed instead""", json_schema_extra = { "linkml_meta": {'domain_of': ['RuleReviewCorrection']} })
    error_type: Optional[RuleReviewErrorTypeEnum] = Field(default=None, description="""The kind of reviewing error""", json_schema_extra = { "linkml_meta": {'domain_of': ['RuleReviewCorrection', 'PredictionAssessment']} })
    evidence: Optional[list[str]] = Field(default=None, description="""Checkable facts behind the correction, one per item, each naming its source: a UniProt accession with a GO id, evidence code and reference (P0CX53 GO:0034517 IGI PMID:39934334), an InterPro id with its official name, a UniProtKB query with its count and release, or a GO id with its label and parent.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ReferenceProteomeAssessment',
                       'AlternativeRecord',
                       'Descriptor',
                       'ComplexUnit',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModelScenario',
                       'ModuleNode',
                       'ModulePart',
                       'ModuleVariantSet',
                       'ModuleAnnoton',
                       'GoCamAssociation',
                       'GoCamActivityReview',
                       'ParticipantSelector',
                       'ModuleContext',
                       'ModuleConnection',
                       'PaintLoss',
                       'BiologicalUnit',
                       'RuleReviewCorrection']} })
    supported_by: Optional[list[SupportingTextInReference]] = Field(default=None, description="""Supporting text from literature or files""", json_schema_extra = { "linkml_meta": {'domain_of': ['AlternativeRecordEvidence',
                       'GeneModelIssue',
                       'ProposedOntologyChange',
                       'SourceDefect',
                       'FindingReview',
                       'Review',
                       'CoreFunction',
                       'ProposedOntologyTerm',
                       'RuleReview',
                       'RuleReviewCorrection',
                       'RuleAnnotationAssessment',
                       'CuratedRule',
                       'ParsimonyAssessment',
                       'LiteratureSupportAssessment',
                       'ConditionOverlapAssessment',
                       'GOSpecificityAssessment',
                       'TaxonomicScopeAssessment',
                       'PredictionAssessment']} })


class EmbeddedRule(ConfiguredBaseModel):
    """
    An embedded representation of an ARBA or UniRule for storage in YAML. Captures the essential structure: conditions (antecedent) and GO annotations (consequent).
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://ai4curation.io/ai-gene-review'})

    rule_id: str = Field(default=..., description="""Original rule ID (e.g., ARBA00026249, UR000000070)""", json_schema_extra = { "linkml_meta": {'domain_of': ['EmbeddedRule']} })
    condition_sets: list[RuleConditionSet] = Field(default=..., description="""List of condition sets (OR-ed together). Each condition set is a conjunction (AND) of conditions. The rule fires if ANY condition set matches.""", json_schema_extra = { "linkml_meta": {'domain_of': ['BiologicalUnit', 'EmbeddedRule', 'CuratedRule']} })
    go_annotations: Optional[list[RuleGOAnnotation]] = Field(default=None, description="""GO terms assigned by this rule""", json_schema_extra = { "linkml_meta": {'domain_of': ['EmbeddedRule', 'CuratedRule']} })
    protein_name_annotations: Optional[list[RuleProteinNameAnnotation]] = Field(default=None, description="""Protein names and EC numbers assigned by this rule (UniProt proteinDescription consequents). Naming rules produce no GO rows directly, but a wrong name or EC number can propagate into GO via EC2GO and into downstream curation.""", json_schema_extra = { "linkml_meta": {'domain_of': ['EmbeddedRule', 'CuratedRule']} })
    catalytic_activity_annotations: Optional[list[RuleCatalyticActivityAnnotation]] = Field(default=None, description="""Catalytic activity statements (Rhea reactions) assigned by this rule.""", json_schema_extra = { "linkml_meta": {'domain_of': ['EmbeddedRule', 'CuratedRule']} })
    ipr2go_redundancy: Optional[InterPro2GORedundancy] = Field(default=None, description="""Analysis of redundancy with InterPro2GO mappings""", json_schema_extra = { "linkml_meta": {'domain_of': ['EmbeddedRule']} })
    entries: list[RuleReviewEntry] = Field(default=..., description="""Entry-centric view of all entities in the rule (domain conditions and GO terms). Each entry tracks its relationships (PREDICTS, PREDICTED_BY, EQUIV) to other entries.""", json_schema_extra = { "linkml_meta": {'domain_of': ['EmbeddedRule']} })
    reviewed_protein_count: Optional[int] = Field(default=None, description="""Number of reviewed (Swiss-Prot) proteins annotated by this rule""", json_schema_extra = { "linkml_meta": {'domain_of': ['EmbeddedRule']} })
    unreviewed_protein_count: Optional[int] = Field(default=None, description="""Number of unreviewed (TrEMBL) proteins annotated by this rule""", json_schema_extra = { "linkml_meta": {'domain_of': ['EmbeddedRule']} })
    created_date: Optional[str] = Field(default=None, description="""Date the rule was created""", json_schema_extra = { "linkml_meta": {'domain_of': ['EmbeddedRule']} })
    modified_date: Optional[str] = Field(default=None, description="""Date the rule was last modified""", json_schema_extra = { "linkml_meta": {'domain_of': ['EmbeddedRule']} })
    retrieved_date: Optional[str] = Field(default=None, description="""Date (YYYY-MM-DD) the rule was fetched from UniProt for this review. Rules change and are withdrawn, so a review describes the rule as of this date.""", json_schema_extra = { "linkml_meta": {'domain_of': ['EmbeddedRule']} })
    source_condition_set_count: Optional[int] = Field(default=None, description="""Number of condition sets in the rule as fetched. When it exceeds the number recorded in condition_sets, the review examined only part of the rule and its verdict must say so.""", ge=0, json_schema_extra = { "linkml_meta": {'domain_of': ['EmbeddedRule']} })
    withdrawn: Optional[bool] = Field(default=None, description="""True when UniProt no longer serves the rule (HTTP 404 at retrieved_date)""", json_schema_extra = { "linkml_meta": {'domain_of': ['EmbeddedRule']} })


class RuleConditionSet(ConfiguredBaseModel):
    """
    A set of conditions that must ALL be true (conjunction/AND). Multiple condition sets in a rule are OR-ed together (disjunction).
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://ai4curation.io/ai-gene-review'})

    number: int = Field(default=..., description="""1-based condition set number (CS1, CS2, CS3, etc.)""", ge=1, json_schema_extra = { "linkml_meta": {'domain_of': ['RuleConditionSet', 'CuratedRuleConditionSet']} })
    conditions: list[RuleCondition] = Field(default=..., description="""Conditions in this set (all must match)""", json_schema_extra = { "linkml_meta": {'domain_of': ['ModuleContext', 'RuleConditionSet', 'CuratedRuleConditionSet']} })
    notes: Optional[str] = Field(default=None, description="""Reviewer notes on this specific condition set""", json_schema_extra = { "linkml_meta": {'domain_of': ['EvidenceItem',
                       'Descriptor',
                       'ComplexUnit',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModuleNode',
                       'Conformance',
                       'ModulePart',
                       'ModuleVariantSet',
                       'ModuleAnnoton',
                       'GoCamAssociation',
                       'Decomposition',
                       'ModuleAssociation',
                       'GoCamReview',
                       'GoCamActivityReview',
                       'ParticipantSelector',
                       'ModuleContext',
                       'ModuleConnection',
                       'BiologicalMeaningAssessment',
                       'BiologicalUnit',
                       'RuleConditionSet',
                       'RuleAnnotationAssessment',
                       'CuratedRule',
                       'CuratedRuleConditionSet',
                       'CuratedRuleCondition',
                       'ReplacedAnnotationSource',
                       'CuratedRuleValidationRun',
                       'ParsimonyAssessment',
                       'LiteratureSupportAssessment',
                       'ConditionOverlapAssessment',
                       'GOSpecificityAssessment',
                       'TaxonomicScopeAssessment']} })
    uniprot_query: Optional[str] = Field(default=None, description="""UniProtKB query equivalent to this condition set""", json_schema_extra = { "linkml_meta": {'domain_of': ['RuleConditionSet', 'CuratedRuleValidationRun']} })
    uniprot_release: Optional[str] = Field(default=None, description="""UniProtKB release the counts below were taken from (e.g. 2026_04)""", json_schema_extra = { "linkml_meta": {'domain_of': ['RuleConditionSet']} })
    matched_count: Optional[int] = Field(default=None, description="""UniProtKB entries matching the set""", ge=0, json_schema_extra = { "linkml_meta": {'domain_of': ['RuleConditionSet', 'CuratedRuleValidationRun']} })
    reviewed_matched_count: Optional[int] = Field(default=None, description="""Reviewed (Swiss-Prot) entries matching the set""", ge=0, json_schema_extra = { "linkml_meta": {'domain_of': ['RuleConditionSet']} })
    reviewed_supported_count: Optional[int] = Field(default=None, description="""Reviewed matches that carry the consequent, or a descendant, on evidence other than this rule (not IEA GO_REF:0000117)""", ge=0, json_schema_extra = { "linkml_meta": {'domain_of': ['RuleConditionSet']} })
    pairwise_overlap: Optional[list[PairwiseOverlap]] = Field(default=None, description="""Pairwise overlap statistics for domain conditions in this set. Only computed for InterPro, FunFam, PANTHER conditions. Provides set difference metrics (uniqueness) and Jaccard similarity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['RuleConditionSet']} })


class RuleCondition(ConfiguredBaseModel):
    """
    A single condition in a rule antecedent
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://ai4curation.io/ai-gene-review'})

    condition_type: ConditionTypeEnum = Field(default=..., description="""Type of condition""", json_schema_extra = { "linkml_meta": {'domain_of': ['RuleCondition', 'CuratedRuleCondition']} })
    value: str = Field(default=..., description="""The condition value (e.g., IPR000001, NCBITaxon:4751)""", json_schema_extra = { "linkml_meta": {'domain_of': ['RuleCondition',
                       'RuleAnnotationAssessment',
                       'CuratedRuleCondition']} })
    curie: Optional[str] = Field(default=None, description="""Normalized CURIE form (e.g., InterPro:IPR000001, NCBITaxon:4751)""", json_schema_extra = { "linkml_meta": {'domain_of': ['RuleCondition']} })
    label: Optional[str] = Field(default=None, description="""Human-readable label""", json_schema_extra = { "linkml_meta": {'domain_of': ['Term',
                       'ComplexUnit',
                       'ModelScenario',
                       'ModuleNode',
                       'ModuleVariantSet',
                       'ModuleAnnoton',
                       'RuleCondition',
                       'RuleAnnotationAssessment',
                       'CuratedRuleCondition',
                       'RuleReviewEntry']} })
    interpro_type: Optional[InterProTypeEnum] = Field(default=None, description="""InterPro entry type (family, domain, active_site, etc.). Only populated for InterPro conditions (condition_type = INTERPRO). Extracted from InterPro metadata or API.""", json_schema_extra = { "linkml_meta": {'domain_of': ['RuleCondition']} })
    negated: Optional[bool] = Field(default=None, description="""Whether this is a negative condition (NOT)""", json_schema_extra = { "linkml_meta": {'domain_of': ['ExistingAnnotation', 'RuleCondition', 'CuratedRuleCondition']} })
    protein_count: Optional[int] = Field(default=None, description="""Number of proteins matching this condition in specified database. Only populated for domain/family conditions (InterPro, FunFam, PANTHER). Null for taxon and other condition types.""", ge=0, json_schema_extra = { "linkml_meta": {'domain_of': ['RuleCondition', 'RuleReviewEntry']} })
    protein_database: Optional[ProteinDatabaseEnum] = Field(default=None, description="""Which protein database was queried (e.g., SWISSPROT, TREMBL). Defaults to SWISSPROT (reviewed proteins only). Important to specify since counts differ dramatically between databases.""", json_schema_extra = { "linkml_meta": {'domain_of': ['RuleCondition', 'PairwiseOverlap']} })
    uniqueness_score: Optional[float] = Field(default=None, description="""Measure of domain uniqueness (0.0 to 1.0). Calculated as 1.0 - mean(containment in other domains in same condition set). High score = more unique/specific domain. Low score = broad domain that commonly co-occurs.""", ge=0.0, le=1.0, json_schema_extra = { "linkml_meta": {'domain_of': ['RuleCondition']} })
    sample_proteins: Optional[list[str]] = Field(default=None, description="""Sample UniProt IDs matching this condition. Only included when protein_count < 20 to avoid bloating files. Limited to max 10 examples.""", json_schema_extra = { "linkml_meta": {'domain_of': ['RuleCondition']} })


class RuleGOAnnotation(ConfiguredBaseModel):
    """
    A GO annotation produced by the rule
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://ai4curation.io/ai-gene-review'})

    go_id: str = Field(default=..., description="""GO term ID (e.g., GO:0004791)""", json_schema_extra = { "linkml_meta": {'domain_of': ['RuleGOAnnotation', 'RedundantAnnotation']} })
    go_label: Optional[str] = Field(default=None, description="""GO term name""", json_schema_extra = { "linkml_meta": {'domain_of': ['RuleGOAnnotation', 'RedundantAnnotation']} })
    aspect: Optional[str] = Field(default=None, description="""GO aspect (F, P, or C)""", json_schema_extra = { "linkml_meta": {'domain_of': ['RuleGOAnnotation']} })


class RuleProteinNameAnnotation(ConfiguredBaseModel):
    """
    A protein name assigned by a rule (UniProt proteinDescription). A naming rule may assign only an EC number with no full name text; UniProt then displays a name derived from the EC number.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://ai4curation.io/ai-gene-review'})

    name_type: Optional[RuleProteinNameTypeEnum] = Field(default=None, description="""Which name slot the rule fills""", json_schema_extra = { "linkml_meta": {'domain_of': ['RuleProteinNameAnnotation']} })
    full_name: Optional[str] = Field(default=None, description="""The full name text, if the rule gives one""", json_schema_extra = { "linkml_meta": {'domain_of': ['RuleProteinNameAnnotation']} })
    short_names: Optional[list[str]] = Field(default=None, description="""Short names assigned with the full name""", json_schema_extra = { "linkml_meta": {'domain_of': ['RuleProteinNameAnnotation']} })
    ec_numbers: Optional[list[str]] = Field(default=None, description="""EC numbers attached to this name (e.g., 1.2.1.75)""", json_schema_extra = { "linkml_meta": {'domain_of': ['RuleProteinNameAnnotation']} })


class RuleCatalyticActivityAnnotation(ConfiguredBaseModel):
    """
    A catalytic activity (reaction) assigned by a rule
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://ai4curation.io/ai-gene-review'})

    reaction_name: Optional[str] = Field(default=None, description="""The reaction as written by UniProt""", json_schema_extra = { "linkml_meta": {'domain_of': ['RuleCatalyticActivityAnnotation']} })
    rhea_id: Optional[str] = Field(default=None, description="""Rhea reaction CURIE (e.g., RHEA:26446)""", json_schema_extra = { "linkml_meta": {'domain_of': ['RuleCatalyticActivityAnnotation']} })
    ec_number: Optional[str] = Field(default=None, description="""EC number of the reaction, if given""", json_schema_extra = { "linkml_meta": {'domain_of': ['RuleCatalyticActivityAnnotation']} })

    @field_validator('rhea_id')
    def pattern_rhea_id(cls, v):
        pattern=re.compile(r"^RHEA:[0-9]+$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.match(element):
                    err_msg = f"Invalid rhea_id format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.match(v):
            err_msg = f"Invalid rhea_id format: {v}"
            raise ValueError(err_msg)
        return v


class RuleAnnotationAssessment(ConfiguredBaseModel):
    """
    Assessment of one consequent of a rule (a GO term, protein name, EC number or catalytic activity) against the proteins the rule matches.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://ai4curation.io/ai-gene-review'})

    annotation_kind: RuleAnnotationKindEnum = Field(default=..., description="""What kind of consequent is assessed""", json_schema_extra = { "linkml_meta": {'domain_of': ['RuleAnnotationAssessment']} })
    value: str = Field(default=..., description="""The consequent itself: a GO id, a name text, an EC number, or a Rhea id""", json_schema_extra = { "linkml_meta": {'domain_of': ['RuleCondition',
                       'RuleAnnotationAssessment',
                       'CuratedRuleCondition']} })
    label: Optional[str] = Field(default=None, description="""Human-readable label (e.g., GO term label or reaction name)""", json_schema_extra = { "linkml_meta": {'domain_of': ['Term',
                       'ComplexUnit',
                       'ModelScenario',
                       'ModuleNode',
                       'ModuleVariantSet',
                       'ModuleAnnoton',
                       'RuleCondition',
                       'RuleAnnotationAssessment',
                       'CuratedRuleCondition',
                       'RuleReviewEntry']} })
    assessment: RuleAnnotationAssessmentEnum = Field(default=..., description="""Whether the consequent is correct for the matched proteins""", json_schema_extra = { "linkml_meta": {'domain_of': ['BiologicalMeaningAssessment',
                       'RuleAnnotationAssessment',
                       'ParsimonyAssessment',
                       'LiteratureSupportAssessment',
                       'ConditionOverlapAssessment',
                       'GOSpecificityAssessment',
                       'TaxonomicScopeAssessment',
                       'PredictionAssessment']} })
    matched_protein_count: Optional[int] = Field(default=None, description="""Number of proteins the rule annotates with this consequent""", ge=0, json_schema_extra = { "linkml_meta": {'domain_of': ['RuleAnnotationAssessment']} })
    incorrect_protein_count: Optional[int] = Field(default=None, description="""Number of those proteins for which the consequent is judged incorrect (state how this was determined in notes)""", ge=0, json_schema_extra = { "linkml_meta": {'domain_of': ['RuleAnnotationAssessment']} })
    correct_examples: Optional[list[str]] = Field(default=None, description="""UniProt accessions for which the consequent is correct""", json_schema_extra = { "linkml_meta": {'domain_of': ['RuleAnnotationAssessment']} })
    incorrect_examples: Optional[list[str]] = Field(default=None, description="""UniProt accessions that carry the consequent from this rule and for which it is incorrect. A protein that only matches the conditions goes in would_match_examples.""", json_schema_extra = { "linkml_meta": {'domain_of': ['RuleAnnotationAssessment']} })
    would_match_examples: Optional[list[str]] = Field(default=None, description="""UniProt accessions that match the rule's conditions and should not carry the consequent, but that the rule does not annotate (typically reviewed entries). They show what the rule does to unreviewed relatives; they are weaker evidence than incorrect_examples.""", json_schema_extra = { "linkml_meta": {'domain_of': ['RuleAnnotationAssessment']} })
    consequent_obsolete: Optional[bool] = Field(default=None, description="""True when the consequent itself no longer exists (an obsolete GO term). This is a ground for DEPRECATE that needs no wrongly annotated protein; the online receipt check confirms it against GO.""", json_schema_extra = { "linkml_meta": {'domain_of': ['RuleAnnotationAssessment']} })
    gene_reviews: Optional[list[str]] = Field(default=None, description="""Paths of gene reviews in this repository that document the problem (e.g., genes/METS5/Msed_1700/Msed_1700-ai-review.yaml)""", json_schema_extra = { "linkml_meta": {'domain_of': ['RuleAnnotationAssessment', 'CuratedRule']} })
    discriminating_features: Optional[list[str]] = Field(default=None, description="""Signatures that separate correct from incorrect matches and could be added as rule conditions (e.g., CDD:cd23940)""", json_schema_extra = { "linkml_meta": {'domain_of': ['RuleAnnotationAssessment']} })
    notes: Optional[str] = Field(default=None, description="""Reasoning for the assessment""", json_schema_extra = { "linkml_meta": {'domain_of': ['EvidenceItem',
                       'Descriptor',
                       'ComplexUnit',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModuleNode',
                       'Conformance',
                       'ModulePart',
                       'ModuleVariantSet',
                       'ModuleAnnoton',
                       'GoCamAssociation',
                       'Decomposition',
                       'ModuleAssociation',
                       'GoCamReview',
                       'GoCamActivityReview',
                       'ParticipantSelector',
                       'ModuleContext',
                       'ModuleConnection',
                       'BiologicalMeaningAssessment',
                       'BiologicalUnit',
                       'RuleConditionSet',
                       'RuleAnnotationAssessment',
                       'CuratedRule',
                       'CuratedRuleConditionSet',
                       'CuratedRuleCondition',
                       'ReplacedAnnotationSource',
                       'CuratedRuleValidationRun',
                       'ParsimonyAssessment',
                       'LiteratureSupportAssessment',
                       'ConditionOverlapAssessment',
                       'GOSpecificityAssessment',
                       'TaxonomicScopeAssessment']} })
    supported_by: Optional[list[SupportingTextInReference]] = Field(default=None, description="""Supporting text from literature or files""", json_schema_extra = { "linkml_meta": {'domain_of': ['AlternativeRecordEvidence',
                       'GeneModelIssue',
                       'ProposedOntologyChange',
                       'SourceDefect',
                       'FindingReview',
                       'Review',
                       'CoreFunction',
                       'ProposedOntologyTerm',
                       'RuleReview',
                       'RuleReviewCorrection',
                       'RuleAnnotationAssessment',
                       'CuratedRule',
                       'ParsimonyAssessment',
                       'LiteratureSupportAssessment',
                       'ConditionOverlapAssessment',
                       'GOSpecificityAssessment',
                       'TaxonomicScopeAssessment',
                       'PredictionAssessment']} })


class CuratedRule(ConfiguredBaseModel):
    """
    An annotation rule curated in this repository (rules/curated/). It couples the sequence-feature logic (domains, families, CDD models) with taxon and module-context conditions in one auditable rule, and records which external annotation source (an InterPro2GO mapping, an ARBA or UniRule rule) it replaces. A rule fires for a protein when ANY condition set holds; a condition set holds when ALL its conditions hold. See rules/curated/README.md.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://ai4curation.io/ai-gene-review',
         'slot_usage': {'id': {'description': 'Rule identifier, CR- followed by four '
                                              'digits (e.g., CR-0001)',
                               'name': 'id',
                               'pattern': '^CR-[0-9]{4}$'}}})

    id: str = Field(default=..., description="""Rule identifier, CR- followed by four digits (e.g., CR-0001)""", json_schema_extra = { "linkml_meta": {'domain_of': ['GeneReview',
                       'AlternativeRecord',
                       'AlternativeProduct',
                       'FunctionalIsoform',
                       'Term',
                       'Reference',
                       'ComplexUnit',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModelScenario',
                       'ModuleNode',
                       'ModuleVariantSet',
                       'ModuleAnnoton',
                       'RuleReview',
                       'CuratedRule',
                       'RuleReviewEntry',
                       'PredictionReview']} })
    description: Optional[str] = Field(default=None, description="""Description of the entity""", json_schema_extra = { "linkml_meta": {'domain_of': ['GeneReview',
                       'AlternativeRecordEvidence',
                       'AlternativeProduct',
                       'GeneModelIssue',
                       'GeneModelComponent',
                       'FunctionalIsoform',
                       'Term',
                       'Descriptor',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModelScenario',
                       'ModuleNode',
                       'GoCamAssociation',
                       'GoCamReview',
                       'ParticipantSelector',
                       'ModuleConnection',
                       'CoreFunction',
                       'Experiment',
                       'RuleReview',
                       'CuratedRule',
                       'PredictionReview'],
         'slot_uri': 'dcterms:description'} })
    references: Optional[list[Reference]] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['GeneReview',
                       'ModuleReview',
                       'GoCamReview',
                       'RuleReview',
                       'CuratedRule',
                       'PredictionReview']} })
    title: str = Field(default=..., description="""Short name of the rule""", json_schema_extra = { "linkml_meta": {'domain_of': ['EvidenceItem',
                       'Reference',
                       'ModuleReview',
                       'ExecutableModel',
                       'GoCamAssociation',
                       'GoCamReview',
                       'CuratedRule']} })
    status: CuratedRuleStatusEnum = Field(default=..., description="""Lifecycle status of the rule""", json_schema_extra = { "linkml_meta": {'domain_of': ['FullTextRequest',
                       'GeneReview',
                       'ReferenceProteomeAssessment',
                       'GeneModelIssue',
                       'ModuleReview',
                       'Conformance',
                       'GoCamReview',
                       'KnowledgeGap',
                       'RuleReview',
                       'CuratedRule',
                       'PredictionReview']} })
    condition_sets: list[CuratedRuleConditionSet] = Field(default=..., description="""Condition sets, OR-ed together""", json_schema_extra = { "linkml_meta": {'domain_of': ['BiologicalUnit', 'EmbeddedRule', 'CuratedRule']} })
    go_annotations: Optional[list[RuleGOAnnotation]] = Field(default=None, description="""GO terms the rule assigns""", json_schema_extra = { "linkml_meta": {'domain_of': ['EmbeddedRule', 'CuratedRule']} })
    protein_name_annotations: Optional[list[RuleProteinNameAnnotation]] = Field(default=None, description="""Protein names and EC numbers the rule assigns""", json_schema_extra = { "linkml_meta": {'domain_of': ['EmbeddedRule', 'CuratedRule']} })
    catalytic_activity_annotations: Optional[list[RuleCatalyticActivityAnnotation]] = Field(default=None, description="""Catalytic activities the rule assigns""", json_schema_extra = { "linkml_meta": {'domain_of': ['EmbeddedRule', 'CuratedRule']} })
    replaces: Optional[list[ReplacedAnnotationSource]] = Field(default=None, description="""External annotation sources this rule is proposed to replace""", json_schema_extra = { "linkml_meta": {'domain_of': ['CuratedRule']} })
    gene_reviews: Optional[list[str]] = Field(default=None, description="""Gene reviews in this repository that motivate or test the rule""", json_schema_extra = { "linkml_meta": {'domain_of': ['RuleAnnotationAssessment', 'CuratedRule']} })
    validation_runs: Optional[list[CuratedRuleValidationRun]] = Field(default=None, description="""Records of checking the rule against UniProtKB""", json_schema_extra = { "linkml_meta": {'domain_of': ['CuratedRule']} })
    notes: Optional[str] = Field(default=None, description="""Curator notes, open questions and known limitations""", json_schema_extra = { "linkml_meta": {'domain_of': ['EvidenceItem',
                       'Descriptor',
                       'ComplexUnit',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModuleNode',
                       'Conformance',
                       'ModulePart',
                       'ModuleVariantSet',
                       'ModuleAnnoton',
                       'GoCamAssociation',
                       'Decomposition',
                       'ModuleAssociation',
                       'GoCamReview',
                       'GoCamActivityReview',
                       'ParticipantSelector',
                       'ModuleContext',
                       'ModuleConnection',
                       'BiologicalMeaningAssessment',
                       'BiologicalUnit',
                       'RuleConditionSet',
                       'RuleAnnotationAssessment',
                       'CuratedRule',
                       'CuratedRuleConditionSet',
                       'CuratedRuleCondition',
                       'ReplacedAnnotationSource',
                       'CuratedRuleValidationRun',
                       'ParsimonyAssessment',
                       'LiteratureSupportAssessment',
                       'ConditionOverlapAssessment',
                       'GOSpecificityAssessment',
                       'TaxonomicScopeAssessment']} })
    supported_by: Optional[list[SupportingTextInReference]] = Field(default=None, description="""Supporting text for the rule's biology""", json_schema_extra = { "linkml_meta": {'domain_of': ['AlternativeRecordEvidence',
                       'GeneModelIssue',
                       'ProposedOntologyChange',
                       'SourceDefect',
                       'FindingReview',
                       'Review',
                       'CoreFunction',
                       'ProposedOntologyTerm',
                       'RuleReview',
                       'RuleReviewCorrection',
                       'RuleAnnotationAssessment',
                       'CuratedRule',
                       'ParsimonyAssessment',
                       'LiteratureSupportAssessment',
                       'ConditionOverlapAssessment',
                       'GOSpecificityAssessment',
                       'TaxonomicScopeAssessment',
                       'PredictionAssessment']} })

    @field_validator('id')
    def pattern_id(cls, v):
        pattern=re.compile(r"^CR-[0-9]{4}$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.match(element):
                    err_msg = f"Invalid id format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.match(v):
            err_msg = f"Invalid id format: {v}"
            raise ValueError(err_msg)
        return v


class CuratedRuleConditionSet(ConfiguredBaseModel):
    """
    A conjunction of conditions; all must hold for the set to hold
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://ai4curation.io/ai-gene-review'})

    number: int = Field(default=..., description="""1-based condition set number""", ge=1, json_schema_extra = { "linkml_meta": {'domain_of': ['RuleConditionSet', 'CuratedRuleConditionSet']} })
    conditions: list[CuratedRuleCondition] = Field(default=..., description="""Conditions in this set (all must hold)""", json_schema_extra = { "linkml_meta": {'domain_of': ['ModuleContext', 'RuleConditionSet', 'CuratedRuleConditionSet']} })
    notes: Optional[str] = Field(default=None, description="""What this condition set captures""", json_schema_extra = { "linkml_meta": {'domain_of': ['EvidenceItem',
                       'Descriptor',
                       'ComplexUnit',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModuleNode',
                       'Conformance',
                       'ModulePart',
                       'ModuleVariantSet',
                       'ModuleAnnoton',
                       'GoCamAssociation',
                       'Decomposition',
                       'ModuleAssociation',
                       'GoCamReview',
                       'GoCamActivityReview',
                       'ParticipantSelector',
                       'ModuleContext',
                       'ModuleConnection',
                       'BiologicalMeaningAssessment',
                       'BiologicalUnit',
                       'RuleConditionSet',
                       'RuleAnnotationAssessment',
                       'CuratedRule',
                       'CuratedRuleConditionSet',
                       'CuratedRuleCondition',
                       'ReplacedAnnotationSource',
                       'CuratedRuleValidationRun',
                       'ParsimonyAssessment',
                       'LiteratureSupportAssessment',
                       'ConditionOverlapAssessment',
                       'GOSpecificityAssessment',
                       'TaxonomicScopeAssessment']} })


class CuratedRuleCondition(ConfiguredBaseModel):
    """
    One condition of a curated rule. Sequence-feature and taxon conditions are tested on the protein. MODULE_CONTEXT conditions are tested on the protein's organism or other context and are exclusion-only: the condition fails only when the module is evaluated as unsatisfiable in that context, and holds when it is satisfiable or not evaluated. A missing component may be a detection gap, so absence of evidence never makes a module condition fail.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://ai4curation.io/ai-gene-review'})

    condition_type: CuratedRuleConditionTypeEnum = Field(default=..., description="""Kind of condition""", json_schema_extra = { "linkml_meta": {'domain_of': ['RuleCondition', 'CuratedRuleCondition']} })
    value: str = Field(default=..., description="""The tested identifier: an InterPro, Pfam, PANTHER, CDD or NCBIfam accession, a CATH FunFam id, an NCBITaxon CURIE, or a MODULE: id""", json_schema_extra = { "linkml_meta": {'domain_of': ['RuleCondition',
                       'RuleAnnotationAssessment',
                       'CuratedRuleCondition']} })
    label: Optional[str] = Field(default=None, description="""Human-readable label""", json_schema_extra = { "linkml_meta": {'domain_of': ['Term',
                       'ComplexUnit',
                       'ModelScenario',
                       'ModuleNode',
                       'ModuleVariantSet',
                       'ModuleAnnoton',
                       'RuleCondition',
                       'RuleAnnotationAssessment',
                       'CuratedRuleCondition',
                       'RuleReviewEntry']} })
    negated: Optional[bool] = Field(default=None, description="""If true the condition holds when the feature is absent (not allowed for MODULE_CONTEXT)""", json_schema_extra = { "linkml_meta": {'domain_of': ['ExistingAnnotation', 'RuleCondition', 'CuratedRuleCondition']} })
    notes: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['EvidenceItem',
                       'Descriptor',
                       'ComplexUnit',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModuleNode',
                       'Conformance',
                       'ModulePart',
                       'ModuleVariantSet',
                       'ModuleAnnoton',
                       'GoCamAssociation',
                       'Decomposition',
                       'ModuleAssociation',
                       'GoCamReview',
                       'GoCamActivityReview',
                       'ParticipantSelector',
                       'ModuleContext',
                       'ModuleConnection',
                       'BiologicalMeaningAssessment',
                       'BiologicalUnit',
                       'RuleConditionSet',
                       'RuleAnnotationAssessment',
                       'CuratedRule',
                       'CuratedRuleConditionSet',
                       'CuratedRuleCondition',
                       'ReplacedAnnotationSource',
                       'CuratedRuleValidationRun',
                       'ParsimonyAssessment',
                       'LiteratureSupportAssessment',
                       'ConditionOverlapAssessment',
                       'GOSpecificityAssessment',
                       'TaxonomicScopeAssessment']} })


class ReplacedAnnotationSource(ConfiguredBaseModel):
    """
    An external annotation source a curated rule is proposed to replace
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://ai4curation.io/ai-gene-review'})

    source_type: AnnotationSourceTypeEnum = Field(default=..., json_schema_extra = { "linkml_meta": {'domain_of': ['ReplacedAnnotationSource']} })
    source_id: str = Field(default=..., description="""The source: an InterPro entry for INTERPRO2GO (e.g., InterPro:IPR005024), or a rule id for ARBA or UNIRULE (e.g., ARBA:ARBA00067001)""", json_schema_extra = { "linkml_meta": {'domain_of': ['EvidenceItem', 'PropagationSource', 'ReplacedAnnotationSource']} })
    consequent: Optional[str] = Field(default=None, description="""What the source assigns (GO id, EC number or Rhea id)""", json_schema_extra = { "linkml_meta": {'domain_of': ['ReplacedAnnotationSource']} })
    review_record: Optional[str] = Field(default=None, description="""Where this repository records the problem with the source (e.g., a row in projects/INTERPRO/interpro2go.sssom.yaml or a rule review YAML)""", json_schema_extra = { "linkml_meta": {'domain_of': ['ReplacedAnnotationSource']} })
    notes: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['EvidenceItem',
                       'Descriptor',
                       'ComplexUnit',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModuleNode',
                       'Conformance',
                       'ModulePart',
                       'ModuleVariantSet',
                       'ModuleAnnoton',
                       'GoCamAssociation',
                       'Decomposition',
                       'ModuleAssociation',
                       'GoCamReview',
                       'GoCamActivityReview',
                       'ParticipantSelector',
                       'ModuleContext',
                       'ModuleConnection',
                       'BiologicalMeaningAssessment',
                       'BiologicalUnit',
                       'RuleConditionSet',
                       'RuleAnnotationAssessment',
                       'CuratedRule',
                       'CuratedRuleConditionSet',
                       'CuratedRuleCondition',
                       'ReplacedAnnotationSource',
                       'CuratedRuleValidationRun',
                       'ParsimonyAssessment',
                       'LiteratureSupportAssessment',
                       'ConditionOverlapAssessment',
                       'GOSpecificityAssessment',
                       'TaxonomicScopeAssessment']} })


class CuratedRuleValidationRun(ConfiguredBaseModel):
    """
    A check of the rule against UniProtKB, comparing the proteins it matches with the proteins the replaced source annotates
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://ai4curation.io/ai-gene-review'})

    run_date: str = Field(default=..., description="""Date of the run (YYYY-MM-DD)""", json_schema_extra = { "linkml_meta": {'domain_of': ['CuratedRuleValidationRun']} })
    uniprot_query: Optional[str] = Field(default=None, description="""The UniProt query equivalent to the rule's sequence and taxon conditions""", json_schema_extra = { "linkml_meta": {'domain_of': ['RuleConditionSet', 'CuratedRuleValidationRun']} })
    matched_count: Optional[int] = Field(default=None, description="""UniProtKB entries the rule matches (module conditions not applied)""", ge=0, json_schema_extra = { "linkml_meta": {'domain_of': ['RuleConditionSet', 'CuratedRuleValidationRun']} })
    replaced_source_count: Optional[int] = Field(default=None, description="""UniProtKB entries the replaced source covers""", ge=0, json_schema_extra = { "linkml_meta": {'domain_of': ['CuratedRuleValidationRun']} })
    notes: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['EvidenceItem',
                       'Descriptor',
                       'ComplexUnit',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModuleNode',
                       'Conformance',
                       'ModulePart',
                       'ModuleVariantSet',
                       'ModuleAnnoton',
                       'GoCamAssociation',
                       'Decomposition',
                       'ModuleAssociation',
                       'GoCamReview',
                       'GoCamActivityReview',
                       'ParticipantSelector',
                       'ModuleContext',
                       'ModuleConnection',
                       'BiologicalMeaningAssessment',
                       'BiologicalUnit',
                       'RuleConditionSet',
                       'RuleAnnotationAssessment',
                       'CuratedRule',
                       'CuratedRuleConditionSet',
                       'CuratedRuleCondition',
                       'ReplacedAnnotationSource',
                       'CuratedRuleValidationRun',
                       'ParsimonyAssessment',
                       'LiteratureSupportAssessment',
                       'ConditionOverlapAssessment',
                       'GOSpecificityAssessment',
                       'TaxonomicScopeAssessment']} })


class PairwiseOverlap(ConfiguredBaseModel):
    """
    Overlap statistics between two domain conditions (InterPro, FunFam, etc.) in the same condition set. Provides set difference metrics to measure uniqueness and redundancy.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://ai4curation.io/ai-gene-review'})

    condition_a: str = Field(default=..., description="""First condition value (e.g., IPR005982)""", json_schema_extra = { "linkml_meta": {'domain_of': ['PairwiseOverlap']} })
    condition_b: str = Field(default=..., description="""Second condition value (e.g., IPR008255)""", json_schema_extra = { "linkml_meta": {'domain_of': ['PairwiseOverlap']} })
    condition_a_label: Optional[str] = Field(default=None, description="""Human-readable label for condition A""", json_schema_extra = { "linkml_meta": {'domain_of': ['PairwiseOverlap']} })
    condition_b_label: Optional[str] = Field(default=None, description="""Human-readable label for condition B""", json_schema_extra = { "linkml_meta": {'domain_of': ['PairwiseOverlap']} })
    protein_database: ProteinDatabaseEnum = Field(default=..., description="""Which protein database was queried (SWISSPROT or TREMBL)""", json_schema_extra = { "linkml_meta": {'domain_of': ['RuleCondition', 'PairwiseOverlap']} })
    count_a: int = Field(default=..., description="""Number of proteins matching condition A in specified database""", ge=0, json_schema_extra = { "linkml_meta": {'domain_of': ['PairwiseOverlap']} })
    count_b: int = Field(default=..., description="""Number of proteins matching condition B in specified database""", ge=0, json_schema_extra = { "linkml_meta": {'domain_of': ['PairwiseOverlap']} })
    intersection_count: int = Field(default=..., description="""Number of proteins matching BOTH A AND B (|A ∩ B|) in specified database""", ge=0, json_schema_extra = { "linkml_meta": {'domain_of': ['PairwiseOverlap', 'RelatedEntry']} })
    a_minus_b_count: int = Field(default=..., description="""Number of proteins in A but not in B (|A - B|). Represents the uniqueness of A with respect to B. High value = A adds unique coverage beyond B. Zero value = A is completely contained in B (A ⊆ B).""", ge=0, json_schema_extra = { "linkml_meta": {'domain_of': ['PairwiseOverlap']} })
    b_minus_a_count: int = Field(default=..., description="""Number of proteins in B but not in A (|B - A|). Represents the uniqueness of B with respect to A. High value = B adds unique coverage beyond A. Zero value = B is completely contained in A (B ⊆ A).""", ge=0, json_schema_extra = { "linkml_meta": {'domain_of': ['PairwiseOverlap']} })
    jaccard_similarity: float = Field(default=..., description="""Jaccard similarity coefficient: |A ∩ B| / |A ∪ B| = intersection / (count_a + count_b - intersection). 0.0 = no overlap, 1.0 = complete overlap.""", ge=0.0, le=1.0, json_schema_extra = { "linkml_meta": {'domain_of': ['PairwiseOverlap', 'RelatedEntry']} })
    containment_a_in_b: float = Field(default=..., description="""Proportion of A contained in B: |A ∩ B| / |A|. 1.0 means A is completely contained in B (A ⊆ B).""", ge=0.0, le=1.0, json_schema_extra = { "linkml_meta": {'domain_of': ['PairwiseOverlap']} })
    containment_b_in_a: float = Field(default=..., description="""Proportion of B contained in A: |A ∩ B| / |B|. 1.0 means B is completely contained in A (B ⊆ A).""", ge=0.0, le=1.0, json_schema_extra = { "linkml_meta": {'domain_of': ['PairwiseOverlap']} })
    interpretation: Optional[OverlapInterpretationEnum] = Field(default=None, description="""Automated interpretation of overlap pattern""", json_schema_extra = { "linkml_meta": {'domain_of': ['PairwiseOverlap']} })
    condition_a_in_sets: Optional[list[int]] = Field(default=None, description="""List of 1-based condition set indices where condition A appears""", ge=1, json_schema_extra = { "linkml_meta": {'domain_of': ['PairwiseOverlap']} })
    condition_b_in_sets: Optional[list[int]] = Field(default=None, description="""List of 1-based condition set indices where condition B appears""", ge=1, json_schema_extra = { "linkml_meta": {'domain_of': ['PairwiseOverlap']} })


class RuleReviewEntry(ConfiguredBaseModel):
    """
    An entity in the rule - either a domain/family condition or a GO term target. Each entry tracks its relationships (predictions, predicted-by, equivalence) to other entries.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://ai4curation.io/ai-gene-review'})

    id: str = Field(default=..., description="""Identifier (IPR005982, GO:0004791, 3.50.50.60:FF:000064, etc.)""", json_schema_extra = { "linkml_meta": {'domain_of': ['GeneReview',
                       'AlternativeRecord',
                       'AlternativeProduct',
                       'FunctionalIsoform',
                       'Term',
                       'Reference',
                       'ComplexUnit',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModelScenario',
                       'ModuleNode',
                       'ModuleVariantSet',
                       'ModuleAnnoton',
                       'RuleReview',
                       'CuratedRule',
                       'RuleReviewEntry',
                       'PredictionReview']} })
    label: Optional[str] = Field(default=None, description="""Human-readable name""", json_schema_extra = { "linkml_meta": {'domain_of': ['Term',
                       'ComplexUnit',
                       'ModelScenario',
                       'ModuleNode',
                       'ModuleVariantSet',
                       'ModuleAnnoton',
                       'RuleCondition',
                       'RuleAnnotationAssessment',
                       'CuratedRuleCondition',
                       'RuleReviewEntry']} })
    type: EntryTypeEnum = Field(default=..., description="""Type of entry (INTERPRO, FUNFAM, PANTHER, GO_TERM, etc.)""", json_schema_extra = { "linkml_meta": {'domain_of': ['AlternativeRecordEvidence',
                       'FunctionalIsoform',
                       'FunctionalIsoformMapping',
                       'RuleReviewEntry']} })
    appears_in_condition_sets: Optional[list[int]] = Field(default=None, description="""Which condition sets (1-based) contain this entry (for domain conditions only)""", ge=1, json_schema_extra = { "linkml_meta": {'domain_of': ['RuleReviewEntry']} })
    protein_count: Optional[int] = Field(default=None, description="""Number of proteins matching this condition (from SwissProt)""", json_schema_extra = { "linkml_meta": {'domain_of': ['RuleCondition', 'RuleReviewEntry']} })
    source: Optional[str] = Field(default=None, description="""Source of this entry if external to the rule (e.g., 'ipr2go' for InterPro entries that map to the same GO term via InterPro2GO but are not part of any condition set)""", json_schema_extra = { "linkml_meta": {'domain_of': ['ConnectionReference', 'ModuleConnection', 'RuleReviewEntry']} })
    asserted_predicted_go_terms: Optional[list[str]] = Field(default=None, description="""GO terms that this entry maps to via external mappings (e.g., ipr2go). Only populated for external entries not in the rule's condition sets.""", json_schema_extra = { "linkml_meta": {'domain_of': ['RuleReviewEntry']} })
    related_entries: Optional[list[RelatedEntry]] = Field(default=None, description="""Relationships to other entries in the rule""", json_schema_extra = { "linkml_meta": {'domain_of': ['RuleReviewEntry']} })


class RelatedEntry(ConfiguredBaseModel):
    """
    A relationship from this entry to another entry in the rule. Categorized as PREDICTS (this → other), PREDICTED_BY (other → this), or EQUIV (bidirectional).
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://ai4curation.io/ai-gene-review'})

    relationship: EntryRelationshipEnum = Field(default=..., description="""Type of relationship""", json_schema_extra = { "linkml_meta": {'domain_of': ['AlternativeRecord', 'RelatedEntry']} })
    target_id: str = Field(default=..., description="""ID of the related entry""", json_schema_extra = { "linkml_meta": {'domain_of': ['RelatedEntry']} })
    containment: Optional[float] = Field(default=None, description="""Containment score (0-1) for the directional relationship. For PREDICTS: this_in_target (how much of this is contained in target). For PREDICTED_BY: target_in_this (how much of target is contained in this). For EQUIV: max of both directions.""", ge=0.0, le=1.0, json_schema_extra = { "linkml_meta": {'domain_of': ['RelatedEntry']} })
    jaccard_similarity: Optional[float] = Field(default=None, description="""Jaccard similarity coefficient (0-1)""", ge=0.0, le=1.0, json_schema_extra = { "linkml_meta": {'domain_of': ['PairwiseOverlap', 'RelatedEntry']} })
    intersection_count: Optional[int] = Field(default=None, description="""Number of proteins in both this and target""", json_schema_extra = { "linkml_meta": {'domain_of': ['PairwiseOverlap', 'RelatedEntry']} })
    exclusive_count: Optional[int] = Field(default=None, description="""Number of proteins exclusive to the \"source\" of the relationship. For PREDICTS: proteins in this but not target. For PREDICTED_BY: proteins in target but not this. For EQUIV: proteins in this but not target (A - B).""", json_schema_extra = { "linkml_meta": {'domain_of': ['RelatedEntry']} })


class InterPro2GORedundancy(ConfiguredBaseModel):
    """
    Analysis of whether rule GO annotations are redundant with existing InterPro2GO mappings from the GO Consortium.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://ai4curation.io/ai-gene-review'})

    redundant_annotations: Optional[list[RedundantAnnotation]] = Field(default=None, description="""GO annotations that already exist in InterPro2GO""", json_schema_extra = { "linkml_meta": {'domain_of': ['InterPro2GORedundancy']} })
    novel_annotations: Optional[list[str]] = Field(default=None, description="""GO IDs not found in InterPro2GO for any rule condition""", json_schema_extra = { "linkml_meta": {'domain_of': ['InterPro2GORedundancy']} })
    summary: Optional[str] = Field(default=None, description="""Human-readable summary of redundancy analysis""", json_schema_extra = { "linkml_meta": {'domain_of': ['GoCamReview',
                       'Review',
                       'InterPro2GORedundancy',
                       'PredictionAssessment']} })


class RedundantAnnotation(ConfiguredBaseModel):
    """
    A GO annotation that is redundant with an existing InterPro2GO mapping
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://ai4curation.io/ai-gene-review'})

    go_id: str = Field(default=..., description="""GO term ID (e.g., GO:0004791)""", json_schema_extra = { "linkml_meta": {'domain_of': ['RuleGOAnnotation', 'RedundantAnnotation']} })
    go_label: Optional[str] = Field(default=None, description="""GO term label""", json_schema_extra = { "linkml_meta": {'domain_of': ['RuleGOAnnotation', 'RedundantAnnotation']} })
    interpro_source: str = Field(default=..., description="""InterPro ID that already maps to this GO term in ipr2go""", json_schema_extra = { "linkml_meta": {'domain_of': ['RedundantAnnotation']} })
    interpro_label: Optional[str] = Field(default=None, description="""InterPro domain label""", json_schema_extra = { "linkml_meta": {'domain_of': ['RedundantAnnotation']} })


class ParsimonyAssessment(ConfiguredBaseModel):
    """
    Assessment of rule parsimony (simplicity vs complexity)
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://ai4curation.io/ai-gene-review'})

    assessment: ParsimonyEnum = Field(default=..., description="""Parsimony assessment value""", json_schema_extra = { "linkml_meta": {'domain_of': ['BiologicalMeaningAssessment',
                       'RuleAnnotationAssessment',
                       'ParsimonyAssessment',
                       'LiteratureSupportAssessment',
                       'ConditionOverlapAssessment',
                       'GOSpecificityAssessment',
                       'TaxonomicScopeAssessment',
                       'PredictionAssessment']} })
    notes: Optional[str] = Field(default=None, description="""Notes on parsimony - e.g., which conditions are redundant""", json_schema_extra = { "linkml_meta": {'domain_of': ['EvidenceItem',
                       'Descriptor',
                       'ComplexUnit',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModuleNode',
                       'Conformance',
                       'ModulePart',
                       'ModuleVariantSet',
                       'ModuleAnnoton',
                       'GoCamAssociation',
                       'Decomposition',
                       'ModuleAssociation',
                       'GoCamReview',
                       'GoCamActivityReview',
                       'ParticipantSelector',
                       'ModuleContext',
                       'ModuleConnection',
                       'BiologicalMeaningAssessment',
                       'BiologicalUnit',
                       'RuleConditionSet',
                       'RuleAnnotationAssessment',
                       'CuratedRule',
                       'CuratedRuleConditionSet',
                       'CuratedRuleCondition',
                       'ReplacedAnnotationSource',
                       'CuratedRuleValidationRun',
                       'ParsimonyAssessment',
                       'LiteratureSupportAssessment',
                       'ConditionOverlapAssessment',
                       'GOSpecificityAssessment',
                       'TaxonomicScopeAssessment']} })
    supported_by: Optional[list[SupportingTextInReference]] = Field(default=None, description="""Supporting text from literature for this assessment""", json_schema_extra = { "linkml_meta": {'domain_of': ['AlternativeRecordEvidence',
                       'GeneModelIssue',
                       'ProposedOntologyChange',
                       'SourceDefect',
                       'FindingReview',
                       'Review',
                       'CoreFunction',
                       'ProposedOntologyTerm',
                       'RuleReview',
                       'RuleReviewCorrection',
                       'RuleAnnotationAssessment',
                       'CuratedRule',
                       'ParsimonyAssessment',
                       'LiteratureSupportAssessment',
                       'ConditionOverlapAssessment',
                       'GOSpecificityAssessment',
                       'TaxonomicScopeAssessment',
                       'PredictionAssessment']} })


class LiteratureSupportAssessment(ConfiguredBaseModel):
    """
    Assessment of literature support for the rule
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://ai4curation.io/ai-gene-review'})

    assessment: LiteratureSupportEnum = Field(default=..., description="""Level of literature support""", json_schema_extra = { "linkml_meta": {'domain_of': ['BiologicalMeaningAssessment',
                       'RuleAnnotationAssessment',
                       'ParsimonyAssessment',
                       'LiteratureSupportAssessment',
                       'ConditionOverlapAssessment',
                       'GOSpecificityAssessment',
                       'TaxonomicScopeAssessment',
                       'PredictionAssessment']} })
    notes: Optional[str] = Field(default=None, description="""Notes on literature support - key papers, gaps in evidence""", json_schema_extra = { "linkml_meta": {'domain_of': ['EvidenceItem',
                       'Descriptor',
                       'ComplexUnit',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModuleNode',
                       'Conformance',
                       'ModulePart',
                       'ModuleVariantSet',
                       'ModuleAnnoton',
                       'GoCamAssociation',
                       'Decomposition',
                       'ModuleAssociation',
                       'GoCamReview',
                       'GoCamActivityReview',
                       'ParticipantSelector',
                       'ModuleContext',
                       'ModuleConnection',
                       'BiologicalMeaningAssessment',
                       'BiologicalUnit',
                       'RuleConditionSet',
                       'RuleAnnotationAssessment',
                       'CuratedRule',
                       'CuratedRuleConditionSet',
                       'CuratedRuleCondition',
                       'ReplacedAnnotationSource',
                       'CuratedRuleValidationRun',
                       'ParsimonyAssessment',
                       'LiteratureSupportAssessment',
                       'ConditionOverlapAssessment',
                       'GOSpecificityAssessment',
                       'TaxonomicScopeAssessment']} })
    supported_by: Optional[list[SupportingTextInReference]] = Field(default=None, description="""Supporting text from literature for this assessment""", json_schema_extra = { "linkml_meta": {'domain_of': ['AlternativeRecordEvidence',
                       'GeneModelIssue',
                       'ProposedOntologyChange',
                       'SourceDefect',
                       'FindingReview',
                       'Review',
                       'CoreFunction',
                       'ProposedOntologyTerm',
                       'RuleReview',
                       'RuleReviewCorrection',
                       'RuleAnnotationAssessment',
                       'CuratedRule',
                       'ParsimonyAssessment',
                       'LiteratureSupportAssessment',
                       'ConditionOverlapAssessment',
                       'GOSpecificityAssessment',
                       'TaxonomicScopeAssessment',
                       'PredictionAssessment']} })


class ConditionOverlapAssessment(ConfiguredBaseModel):
    """
    Assessment of overlap between rule conditions
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://ai4curation.io/ai-gene-review'})

    assessment: OverlapEnum = Field(default=..., description="""Overlap assessment value""", json_schema_extra = { "linkml_meta": {'domain_of': ['BiologicalMeaningAssessment',
                       'RuleAnnotationAssessment',
                       'ParsimonyAssessment',
                       'LiteratureSupportAssessment',
                       'ConditionOverlapAssessment',
                       'GOSpecificityAssessment',
                       'TaxonomicScopeAssessment',
                       'PredictionAssessment']} })
    notes: Optional[str] = Field(default=None, description="""Notes on condition overlap - e.g., \"IPR000001 and IPR000002 both represent the same structural domain\" or \"FunFam subsumes the InterPro entry\"""", json_schema_extra = { "linkml_meta": {'domain_of': ['EvidenceItem',
                       'Descriptor',
                       'ComplexUnit',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModuleNode',
                       'Conformance',
                       'ModulePart',
                       'ModuleVariantSet',
                       'ModuleAnnoton',
                       'GoCamAssociation',
                       'Decomposition',
                       'ModuleAssociation',
                       'GoCamReview',
                       'GoCamActivityReview',
                       'ParticipantSelector',
                       'ModuleContext',
                       'ModuleConnection',
                       'BiologicalMeaningAssessment',
                       'BiologicalUnit',
                       'RuleConditionSet',
                       'RuleAnnotationAssessment',
                       'CuratedRule',
                       'CuratedRuleConditionSet',
                       'CuratedRuleCondition',
                       'ReplacedAnnotationSource',
                       'CuratedRuleValidationRun',
                       'ParsimonyAssessment',
                       'LiteratureSupportAssessment',
                       'ConditionOverlapAssessment',
                       'GOSpecificityAssessment',
                       'TaxonomicScopeAssessment']} })
    supported_by: Optional[list[SupportingTextInReference]] = Field(default=None, description="""Supporting text from literature for this assessment""", json_schema_extra = { "linkml_meta": {'domain_of': ['AlternativeRecordEvidence',
                       'GeneModelIssue',
                       'ProposedOntologyChange',
                       'SourceDefect',
                       'FindingReview',
                       'Review',
                       'CoreFunction',
                       'ProposedOntologyTerm',
                       'RuleReview',
                       'RuleReviewCorrection',
                       'RuleAnnotationAssessment',
                       'CuratedRule',
                       'ParsimonyAssessment',
                       'LiteratureSupportAssessment',
                       'ConditionOverlapAssessment',
                       'GOSpecificityAssessment',
                       'TaxonomicScopeAssessment',
                       'PredictionAssessment']} })


class GOSpecificityAssessment(ConfiguredBaseModel):
    """
    Assessment of GO term specificity
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://ai4curation.io/ai-gene-review'})

    assessment: SpecificityEnum = Field(default=..., description="""Specificity assessment value""", json_schema_extra = { "linkml_meta": {'domain_of': ['BiologicalMeaningAssessment',
                       'RuleAnnotationAssessment',
                       'ParsimonyAssessment',
                       'LiteratureSupportAssessment',
                       'ConditionOverlapAssessment',
                       'GOSpecificityAssessment',
                       'TaxonomicScopeAssessment',
                       'PredictionAssessment']} })
    notes: Optional[str] = Field(default=None, description="""Notes on specificity - suggested alternative terms if too broad/narrow""", json_schema_extra = { "linkml_meta": {'domain_of': ['EvidenceItem',
                       'Descriptor',
                       'ComplexUnit',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModuleNode',
                       'Conformance',
                       'ModulePart',
                       'ModuleVariantSet',
                       'ModuleAnnoton',
                       'GoCamAssociation',
                       'Decomposition',
                       'ModuleAssociation',
                       'GoCamReview',
                       'GoCamActivityReview',
                       'ParticipantSelector',
                       'ModuleContext',
                       'ModuleConnection',
                       'BiologicalMeaningAssessment',
                       'BiologicalUnit',
                       'RuleConditionSet',
                       'RuleAnnotationAssessment',
                       'CuratedRule',
                       'CuratedRuleConditionSet',
                       'CuratedRuleCondition',
                       'ReplacedAnnotationSource',
                       'CuratedRuleValidationRun',
                       'ParsimonyAssessment',
                       'LiteratureSupportAssessment',
                       'ConditionOverlapAssessment',
                       'GOSpecificityAssessment',
                       'TaxonomicScopeAssessment']} })
    supported_by: Optional[list[SupportingTextInReference]] = Field(default=None, description="""Supporting text from literature for this assessment""", json_schema_extra = { "linkml_meta": {'domain_of': ['AlternativeRecordEvidence',
                       'GeneModelIssue',
                       'ProposedOntologyChange',
                       'SourceDefect',
                       'FindingReview',
                       'Review',
                       'CoreFunction',
                       'ProposedOntologyTerm',
                       'RuleReview',
                       'RuleReviewCorrection',
                       'RuleAnnotationAssessment',
                       'CuratedRule',
                       'ParsimonyAssessment',
                       'LiteratureSupportAssessment',
                       'ConditionOverlapAssessment',
                       'GOSpecificityAssessment',
                       'TaxonomicScopeAssessment',
                       'PredictionAssessment']} })


class TaxonomicScopeAssessment(ConfiguredBaseModel):
    """
    Assessment of taxonomic restriction appropriateness
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://ai4curation.io/ai-gene-review'})

    assessment: TaxonomicScopeEnum = Field(default=..., description="""Taxonomic scope assessment value""", json_schema_extra = { "linkml_meta": {'domain_of': ['BiologicalMeaningAssessment',
                       'RuleAnnotationAssessment',
                       'ParsimonyAssessment',
                       'LiteratureSupportAssessment',
                       'ConditionOverlapAssessment',
                       'GOSpecificityAssessment',
                       'TaxonomicScopeAssessment',
                       'PredictionAssessment']} })
    notes: Optional[str] = Field(default=None, description="""Notes on taxonomic scope - suggested changes to taxon constraints""", json_schema_extra = { "linkml_meta": {'domain_of': ['EvidenceItem',
                       'Descriptor',
                       'ComplexUnit',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModuleNode',
                       'Conformance',
                       'ModulePart',
                       'ModuleVariantSet',
                       'ModuleAnnoton',
                       'GoCamAssociation',
                       'Decomposition',
                       'ModuleAssociation',
                       'GoCamReview',
                       'GoCamActivityReview',
                       'ParticipantSelector',
                       'ModuleContext',
                       'ModuleConnection',
                       'BiologicalMeaningAssessment',
                       'BiologicalUnit',
                       'RuleConditionSet',
                       'RuleAnnotationAssessment',
                       'CuratedRule',
                       'CuratedRuleConditionSet',
                       'CuratedRuleCondition',
                       'ReplacedAnnotationSource',
                       'CuratedRuleValidationRun',
                       'ParsimonyAssessment',
                       'LiteratureSupportAssessment',
                       'ConditionOverlapAssessment',
                       'GOSpecificityAssessment',
                       'TaxonomicScopeAssessment']} })
    supported_by: Optional[list[SupportingTextInReference]] = Field(default=None, description="""Supporting text from literature for this assessment""", json_schema_extra = { "linkml_meta": {'domain_of': ['AlternativeRecordEvidence',
                       'GeneModelIssue',
                       'ProposedOntologyChange',
                       'SourceDefect',
                       'FindingReview',
                       'Review',
                       'CoreFunction',
                       'ProposedOntologyTerm',
                       'RuleReview',
                       'RuleReviewCorrection',
                       'RuleAnnotationAssessment',
                       'CuratedRule',
                       'ParsimonyAssessment',
                       'LiteratureSupportAssessment',
                       'ConditionOverlapAssessment',
                       'GOSpecificityAssessment',
                       'TaxonomicScopeAssessment',
                       'PredictionAssessment']} })


class PredictionReview(ConfiguredBaseModel):
    """
    Review of computational/ML predictions for a gene that are NOT in the curated GOA/UniProt annotations. This captures predictions from methods like DeepECTF, PANTHER/IBA, InterPro2GO, CLEAN, GloEC, MAPred, etc. and evaluates them against literature and bioinformatic evidence. Inspired by the systematic evaluation in de Crécy-Lagard et al. 2025 (PMID:40703034).
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://ai4curation.io/ai-gene-review',
         'slot_usage': {'description': {'description': 'Summary of the prediction '
                                                       'review findings',
                                        'name': 'description',
                                        'recommended': True},
                        'id': {'description': 'UniProt accession for the gene product',
                               'name': 'id'}}})

    id: str = Field(default=..., description="""UniProt accession for the gene product""", json_schema_extra = { "linkml_meta": {'domain_of': ['GeneReview',
                       'AlternativeRecord',
                       'AlternativeProduct',
                       'FunctionalIsoform',
                       'Term',
                       'Reference',
                       'ComplexUnit',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModelScenario',
                       'ModuleNode',
                       'ModuleVariantSet',
                       'ModuleAnnoton',
                       'RuleReview',
                       'CuratedRule',
                       'RuleReviewEntry',
                       'PredictionReview']} })
    gene_symbol: str = Field(default=..., description="""Symbol of the gene""", json_schema_extra = { "linkml_meta": {'domain_of': ['GeneReview', 'PredictionReview']} })
    taxon: Term = Field(default=..., description="""The NCBI Taxonomy term for the organism. The id must be a real NCBITaxon id and the label must be its NCBITaxon label, verbatim (term validation checks both via the NCBITaxonEnum binding).""", json_schema_extra = { "linkml_meta": {'bindings': [{'binds_value_of': 'id',
                       'obligation_level': 'REQUIRED',
                       'range': 'NCBITaxonEnum'}],
         'domain_of': ['GeneReview',
                       'GoCamReview',
                       'ParticipantSelector',
                       'PredictionReview']} })
    description: Optional[str] = Field(default=None, description="""Summary of the prediction review findings""", json_schema_extra = { "linkml_meta": {'domain_of': ['GeneReview',
                       'AlternativeRecordEvidence',
                       'AlternativeProduct',
                       'GeneModelIssue',
                       'GeneModelComponent',
                       'FunctionalIsoform',
                       'Term',
                       'Descriptor',
                       'ModuleReview',
                       'ExecutableModel',
                       'ModelScenario',
                       'ModuleNode',
                       'GoCamAssociation',
                       'GoCamReview',
                       'ParticipantSelector',
                       'ModuleConnection',
                       'CoreFunction',
                       'Experiment',
                       'RuleReview',
                       'CuratedRule',
                       'PredictionReview'],
         'recommended': True,
         'slot_uri': 'dcterms:description'} })
    references: Optional[list[Reference]] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['GeneReview',
                       'ModuleReview',
                       'GoCamReview',
                       'RuleReview',
                       'CuratedRule',
                       'PredictionReview']} })
    status: Optional[GeneReviewStatusEnum] = Field(default=None, description="""Overall status of the gene review""", json_schema_extra = { "linkml_meta": {'domain_of': ['FullTextRequest',
                       'GeneReview',
                       'ReferenceProteomeAssessment',
                       'GeneModelIssue',
                       'ModuleReview',
                       'Conformance',
                       'GoCamReview',
                       'KnowledgeGap',
                       'RuleReview',
                       'CuratedRule',
                       'PredictionReview'],
         'recommended': True} })
    locus_tag: Optional[str] = Field(default=None, description="""Locus tag for the gene (e.g., b1267 for E. coli)""", json_schema_extra = { "linkml_meta": {'domain_of': ['PredictionReview']} })
    source_documents: Optional[list[str]] = Field(default=None, description="""Paths to supporting source documents (e.g., reasoning traces, raw model outputs) for provenance""", json_schema_extra = { "linkml_meta": {'domain_of': ['PredictionReview']} })
    predictions: Optional[list[PredictedAnnotation]] = Field(default=None, description="""List of predictions to review""", json_schema_extra = { "linkml_meta": {'domain_of': ['PredictionReview']} })


class PredictedAnnotation(ConfiguredBaseModel):
    """
    A single computational prediction and its review. Each prediction comes from a specific method and predicts a term (EC number, GO term, etc.) for the gene.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://ai4curation.io/ai-gene-review'})

    source_method: str = Field(default=..., description="""Name of the prediction method (e.g., DeepECTF, PANTHER_IBA, InterPro2GO, CLEAN, GloEC, MAPred, ProteinInfer)""", json_schema_extra = { "linkml_meta": {'domain_of': ['PredictedAnnotation']} })
    source_version: Optional[str] = Field(default=None, description="""Version or date of the prediction method""", json_schema_extra = { "linkml_meta": {'domain_of': ['PredictedAnnotation']} })
    source_reference_id: Optional[str] = Field(default=None, description="""Reference for the prediction method or study (e.g., PMID:37820725 for the Kim et al. 2023 DeepECTF study)""", json_schema_extra = { "linkml_meta": {'domain_of': ['PredictedAnnotation']} })
    predicted_term: Term = Field(default=..., description="""The predicted term (GO term, EC number, etc.)""", json_schema_extra = { "linkml_meta": {'domain_of': ['PredictedAnnotation']} })
    predicted_term_type: PredictedTermTypeEnum = Field(default=..., description="""Type of predicted term (EC, GO_MF, GO_BP, GO_CC)""", json_schema_extra = { "linkml_meta": {'domain_of': ['PredictedAnnotation']} })
    review: PredictionAssessment = Field(default=..., description="""Assessment of this prediction""", json_schema_extra = { "linkml_meta": {'domain_of': ['ExistingAnnotation', 'PredictedAnnotation']} })


class PredictionAssessment(ConfiguredBaseModel):
    """
    Assessment of a single computational prediction. Uses categories from de Crécy-Lagard et al. 2025 (PMID:40703034) plus extensions for GO predictions.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://ai4curation.io/ai-gene-review'})

    assessment: PredictionAssessmentEnum = Field(default=..., description="""Assessment category for this prediction""", json_schema_extra = { "linkml_meta": {'domain_of': ['BiologicalMeaningAssessment',
                       'RuleAnnotationAssessment',
                       'ParsimonyAssessment',
                       'LiteratureSupportAssessment',
                       'ConditionOverlapAssessment',
                       'GOSpecificityAssessment',
                       'TaxonomicScopeAssessment',
                       'PredictionAssessment']} })
    confidence_score: int = Field(default=..., description="""Confidence score following de Crécy-Lagard et al. 2025: 2 = concordant with evidence, 1 = uncertain, 0 = discordant with evidence""", ge=0, le=2, json_schema_extra = { "linkml_meta": {'domain_of': ['PredictionAssessment']} })
    error_type: Optional[PredictionErrorTypeEnum] = Field(default=None, description="""Type of error that led to the incorrect prediction, following Table 1 of de Crécy-Lagard et al. 2025""", json_schema_extra = { "linkml_meta": {'domain_of': ['RuleReviewCorrection', 'PredictionAssessment']} })
    summary: str = Field(default=..., description="""Summary of the assessment rationale""", json_schema_extra = { "linkml_meta": {'domain_of': ['GoCamReview',
                       'Review',
                       'InterPro2GORedundancy',
                       'PredictionAssessment']} })
    supported_by: Optional[list[SupportingTextInReference]] = Field(default=None, description="""Supporting evidence for the assessment""", json_schema_extra = { "linkml_meta": {'domain_of': ['AlternativeRecordEvidence',
                       'GeneModelIssue',
                       'ProposedOntologyChange',
                       'SourceDefect',
                       'FindingReview',
                       'Review',
                       'CoreFunction',
                       'ProposedOntologyTerm',
                       'RuleReview',
                       'RuleReviewCorrection',
                       'RuleAnnotationAssessment',
                       'CuratedRule',
                       'ParsimonyAssessment',
                       'LiteratureSupportAssessment',
                       'ConditionOverlapAssessment',
                       'GOSpecificityAssessment',
                       'TaxonomicScopeAssessment',
                       'PredictionAssessment']} })


# Model rebuild
# see https://pydantic-docs.helpmanual.io/usage/models/#rebuilding-a-model
SupportingText.model_rebuild()
QuotedText.model_rebuild()
SupportingTextInReference.model_rebuild()
FullTextRequest.model_rebuild()
EvidenceItem.model_rebuild()
GeneReview.model_rebuild()
ReferenceProteomeAssessment.model_rebuild()
AlternativeRecord.model_rebuild()
AlternativeRecordEvidence.model_rebuild()
AlternativeProduct.model_rebuild()
GeneModelIssue.model_rebuild()
GeneModelComponent.model_rebuild()
FunctionalIsoform.model_rebuild()
FunctionalIsoformMapping.model_rebuild()
Term.model_rebuild()
Reference.model_rebuild()
ReferenceReview.model_rebuild()
ReferenceReplacement.model_rebuild()
ProposedOntologyChange.model_rebuild()
SourceDefect.model_rebuild()
Finding.model_rebuild()
FindingReview.model_rebuild()
Descriptor.model_rebuild()
ChemicalEntityDescriptor.model_rebuild()
GeneDescriptor.model_rebuild()
GeneProductDescriptor.model_rebuild()
FamilyDescriptor.model_rebuild()
CladeNodeDescriptor.model_rebuild()
AncestralNodeDescriptor.model_rebuild()
DomainDescriptor.model_rebuild()
CellularComponentDescriptor.model_rebuild()
ProteinComplexDescriptor.model_rebuild()
ComplexUnit.model_rebuild()
CellTypeDescriptor.model_rebuild()
AnatomicalEntityDescriptor.model_rebuild()
DevelopmentalStageDescriptor.model_rebuild()
TaxonDescriptor.model_rebuild()
MolecularFunctionDescriptor.model_rebuild()
BiologicalProcessDescriptor.model_rebuild()
RelationDescriptor.model_rebuild()
ModuleReview.model_rebuild()
LogicExpression.model_rebuild()
ExecutableModel.model_rebuild()
ModelScenario.model_rebuild()
ScenarioSetting.model_rebuild()
ConnectionReference.model_rebuild()
ModuleNode.model_rebuild()
Conformance.model_rebuild()
ModulePart.model_rebuild()
ModuleVariantSet.model_rebuild()
ModuleAnnoton.model_rebuild()
GoCamAssociation.model_rebuild()
Decomposition.model_rebuild()
ModuleAssociation.model_rebuild()
GoCamReview.model_rebuild()
GoCamActivityReview.model_rebuild()
ParticipantSelector.model_rebuild()
ModuleContext.model_rebuild()
ModuleConnection.model_rebuild()
ExistingAnnotation.model_rebuild()
Review.model_rebuild()
ConsistencyException.model_rebuild()
PropagationReview.model_rebuild()
PaintLoss.model_rebuild()
ResidueClaim.model_rebuild()
ResiduePosition.model_rebuild()
ResidueMapping.model_rebuild()
PropagationSource.model_rebuild()
CoreFunction.model_rebuild()
AnnotationExtension.model_rebuild()
TermMapping.model_rebuild()
ProposedOntologyTerm.model_rebuild()
KnowledgeGap.model_rebuild()
Experiment.model_rebuild()
Question.model_rebuild()
RuleReview.model_rebuild()
BiologicalMeaningAssessment.model_rebuild()
BiologicalUnit.model_rebuild()
RuleReviewCorrection.model_rebuild()
EmbeddedRule.model_rebuild()
RuleConditionSet.model_rebuild()
RuleCondition.model_rebuild()
RuleGOAnnotation.model_rebuild()
RuleProteinNameAnnotation.model_rebuild()
RuleCatalyticActivityAnnotation.model_rebuild()
RuleAnnotationAssessment.model_rebuild()
CuratedRule.model_rebuild()
CuratedRuleConditionSet.model_rebuild()
CuratedRuleCondition.model_rebuild()
ReplacedAnnotationSource.model_rebuild()
CuratedRuleValidationRun.model_rebuild()
PairwiseOverlap.model_rebuild()
RuleReviewEntry.model_rebuild()
RelatedEntry.model_rebuild()
InterPro2GORedundancy.model_rebuild()
RedundantAnnotation.model_rebuild()
ParsimonyAssessment.model_rebuild()
LiteratureSupportAssessment.model_rebuild()
ConditionOverlapAssessment.model_rebuild()
GOSpecificityAssessment.model_rebuild()
TaxonomicScopeAssessment.model_rebuild()
PredictionReview.model_rebuild()
PredictedAnnotation.model_rebuild()
PredictionAssessment.model_rebuild()
