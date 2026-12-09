---
title: 6. Domänenarchitektur
nav_order: 7
---

# 6. Domänenarchitektur und Governance
{: .no_toc }

1. TOC
{:toc}

![Domänen, Workspaces und Umgebungen](assets/domaenen.svg)

## Was Domänen in Fabric leisten

- Eine **Domäne** gruppiert Workspaces logisch, zum Beispiel nach Geschäftsbereich oder Standort. Darunter sind **Unterdomänen** möglich.
- **Fabric-Admins** legen Domänen an, benennen Domänen-Admins und -Mitwirkende und ordnen Workspaces zu.
- **Domänen-Admins** verwalten ihre Domäne, können sie aber nicht löschen oder umbenennen.
- Tenant-Admins können bestimmte Tenant-Einstellungen an Domänen **delegieren** (etwa Zertifizierung). Eine Einstellung wird entweder über Domänen **oder** über Kapazitäten delegiert, nicht über beide.
- Im **OneLake-Katalog** lassen sich Daten nach Domäne filtern. Das macht Datenprodukte auffindbar.
- Unterdomänen haben keine eigenen Admins, es gelten die Admins der übergeordneten Domäne.

Quellen: [Microsoft Learn – Fabric domains](https://learn.microsoft.com/fabric/governance/domains), [Microsoft Learn – Domains best practices](https://learn.microsoft.com/fabric/governance/domains-best-practices), [Microsoft Learn – Delegate settings](https://learn.microsoft.com/fabric/admin/delegate-settings), [Microsoft Fabric Blog – Data Mesh mit Domänen](https://community.fabric.microsoft.com/blog/fbc_fabricupdatesblogs/easily-implement-data-mesh-architecture-with-domains-in-fabric/5172019).

## Zwei Schnittmuster für das Szenario

### Muster 1 – Domänen nach Standort (empfohlen)

```
Tenant
├── Domäne: Zentrale Datenplattform
│   ├── ZEN-Bronze  (Dev | Test | Prod)
│   ├── ZEN-SilberGold  (Dev | Test | Prod)
│   └── ZEN-Modelle  (Dev | Test | Prod)
├── Domäne: Standort 1
│   ├── Unterdomäne: Produktion   → ST1-Produktion-Silber, ST1-Produktion-Berichte
│   ├── Unterdomäne: Vertrieb     → ST1-Vertrieb-Berichte
│   └── Unterdomäne: Finanzen     → ST1-Finanzen-Berichte
├── Domäne: Standort 2  (gleiches Schema)
```

Passt zur Idee „ein Workspace und eine Kapazität je Standort“. Jeder Standort hat einen Domänen-Admin, der Fachbereiche selbst organisiert.

### Muster 2 – Domänen nach Fachbereich

```
Tenant
├── Domäne: Finanzen    → Unterdomänen Standort 1, 2
├── Domäne: Vertrieb    → Unterdomänen Standort 1, 2
├── Domäne: Produktion  → Unterdomänen Standort 1, 2
```

Passt, wenn Fachbereiche standortübergreifend geführt werden (zum Beispiel ein Konzerncontrolling).

{: .note }
> **Domäne und Kapazität sind unabhängig.** Eine Domäne kann Workspaces auf mehreren Kapazitäten enthalten und umgekehrt. Kostenverrechnung läuft über die Kapazität, Zuständigkeit über die Domäne.

## Namenskonvention (Vorschlag)

`<Bereich>-<Inhalt>-<Umgebung>`, zum Beispiel `ZEN-SilberGold-PROD`, `ST2-Produktion-DEV`.

## Governance-Bausteine

| Baustein | Zweck | Quelle |
|---|---|---|
| Workspace-Rollen | Admin, Member, Contributor, Viewer, wenig Rechte vergeben | [Learn – Workspace roles](https://learn.microsoft.com/fabric/fundamentals/roles-workspaces) |
| OneLake Security / Datenzugriffsrollen | Zeilen- und Ordnerrechte direkt in OneLake | [Learn – OneLake security](https://learn.microsoft.com/fabric/onelake/security/get-started-security) |
| Zertifizierung und Promotion | Kennzeichnet vertrauenswürdige Modelle für Abteilungen | [Learn – Endorsement](https://learn.microsoft.com/fabric/governance/endorsement-overview) |
| Microsoft Purview / Vertraulichkeitsbezeichnungen | Klassifizierung, Datenherkunft | [Learn – Purview in Fabric](https://learn.microsoft.com/fabric/governance/microsoft-purview-fabric) |
| Capacity Metrics App | Verbrauch je Workspace, Kostenverrechnung | [Learn – Metrics app](https://learn.microsoft.com/fabric/enterprise/metrics-app) |
