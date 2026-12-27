# GP5 (glycoprotein V) — curation notes

Human GP5, UniProtKB:P40197. Platelet-receptor batch. Research by hand.

## The loosest subunit

GPV joins the GPIbα/GPIbβ/GPIX assembly non-covalently and, unlike the other three, is **not required for
surface expression** — GPV-null platelets express GPIb-IX normally and lack the Bernard-Soulier phenotype.
That is why its row set is the thinnest of the four: 38 rows, and after removing bare protein binding its
only non-process statement is membership of the complex.

Its distinguishing feature is that **thrombin cleaves it from the platelet surface**, which makes soluble
GPV a used marker of platelet activation. Loss of GPV *increases* thrombin responsiveness, which suggests
it restrains GPIbα-dependent thrombin signalling rather than contributing to adhesion.

## No molecular function at all

That restraining role is neither a binding nor a structural activity, and GPV carries no MF annotation
once bare protein binding goes. Raised as the gene's suggested question: is there a way to express a
subunit that damps its own complex's output?

`GO:1990779` is accepted, stated identically on GP1BA, GP1BB and the already-reviewed GP9, so all four
subunits are consistent across the corpus. The extracellular-exosome row is kept with a note that for
*this* subunit a soluble pool genuinely exists, by thrombin cleavage.
