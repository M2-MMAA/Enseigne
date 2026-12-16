## Diagramme de cas d'utilisation V2

```mermaid
flowchart LR
    V["🧑‍🔧 Vendeur"]
    D["👨‍💼 Directeur"]

    subgraph Enseigne
        UC1([Enregistrer un achat])
        UC2([Attribuer le montant au vendeur du rayon])
        UC3([Calculer le montant total d'un vendeur])
        UC4([Calculer le montant total d'un rayon])
        UC5([Calculer le montant total d'un secteur d'activité])
        UC6([Imprimer la fiche signalétique d'un vendeur])
        UC7([Calculer le montant moyen d'achat par client])
    end

    V --- UC1
    V --- UC3

    D --- UC3
    D --- UC4
    D --- UC5
    D --- UC6
    D --- UC7

    UC1 -. "«include»" .-> UC2

    style V fill:transparent,stroke:none
    style D fill:transparent,stroke:none
    style Enseigne fill:#faf8ff,stroke:#9673c4,color:#000

    classDef cas fill:#ede7f6,stroke:#9673c4,color:#000
    class UC1,UC2,UC3,UC4,UC5,UC6,UC7 cas
```
