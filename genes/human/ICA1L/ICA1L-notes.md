## Golgi localization

The 2025-06-18 UniProt flat file for Q8NDH6 carries a GO_Central IBA to
`GO:0005794` Golgi apparatus that is not present in the local QuickGO GOA export.
I have not added it as an extra review row in this cleanup PR because the present
evidence for human ICA1L still looks indirect: the local literature summary rests
on ICA1/ICA69 localization and BAR-domain secretory-pathway inference, and no
primary human ICA1L paper was found that directly places ICA1L at the Golgi.
The existing `GO:0012505` endomembrane-system row retains the broader prediction.
