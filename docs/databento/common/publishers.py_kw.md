# Keywords: databento/common/publishers.py

**Total Keywords Extracted:** 208
**Source File:** [databento/common/publishers.py](./publishers.py_docs.md)

---

## Classs

### `Dataset`

**Type:** class

**Context:** A source of data.

    GLBX_MDP3
        CME MDP 3.0 Market Data.
    XNAS_ITCH
        Nasdaq TotalView-ITCH.
    XBOS_ITCH
        Nasdaq BX TotalView-ITCH.
    XPSX_ITCH
        Nasdaq PSX TotalVie

**Documentation:** See [databento/common/publishers.py](./publishers.py_docs.md)

---

### `Publisher`

**Type:** class

**Context:** A specific Venue from a specific data source.

    GLBX_MDP3_GLBX
        CME Globex MDP 3.0.
    XNAS_ITCH_XNAS
        Nasdaq TotalView-ITCH.
    XBOS_ITCH_XBOS
        Nasdaq BX TotalView-ITCH.
   

**Documentation:** See [databento/common/publishers.py](./publishers.py_docs.md)

---

### `Venue`

**Type:** class

**Context:** A trading execution venue.

    GLBX
        CME Globex.
    XNAS
        Nasdaq - All Markets.
    XBOS
        Nasdaq OMX BX.
    XPSX
        Nasdaq OMX PSX.
    BATS
        Cboe BZX U.S. Equities

**Documentation:** See [databento/common/publishers.py](./publishers.py_docs.md)

---

## Functions

### `dataset`

**Type:** function

**Context:** Get a Publisher's Dataset.

**Documentation:** See [databento/common/publishers.py](./publishers.py_docs.md)

---

### `description`

**Type:** function

**Context:** Get a Publisher's description.

**Documentation:** See [databento/common/publishers.py](./publishers.py_docs.md)

---

### `from_int`

**Type:** function

**Context:** Get a Publisher from the given integer value.

**Documentation:** See [databento/common/publishers.py](./publishers.py_docs.md)

---

### `to_int`

**Type:** function

**Context:** Get a Publisher's integer value.

**Documentation:** See [databento/common/publishers.py](./publishers.py_docs.md)

---

### `venue`

**Type:** function

**Context:** Get a Publisher's Venue.

**Documentation:** See [databento/common/publishers.py](./publishers.py_docs.md)

---

## Imports

### `Enum`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/publishers.py](./publishers.py_docs.md)

---

### `StringyMixin`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/publishers.py](./publishers.py_docs.md)

---

### `annotations`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/publishers.py](./publishers.py_docs.md)

---

### `coercible`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/publishers.py](./publishers.py_docs.md)

---

### `common`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/publishers.py](./publishers.py_docs.md)

---

### `databento`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/publishers.py](./publishers.py_docs.md)

---

### `enum`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/publishers.py](./publishers.py_docs.md)

---

### `enums`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/publishers.py](./publishers.py_docs.md)

---

### `from`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/publishers.py](./publishers.py_docs.md)

---

### `import`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/publishers.py](./publishers.py_docs.md)

---

### `unique`

**Type:** import

**Context:** Imported from __future__

**Documentation:** See [databento/common/publishers.py](./publishers.py_docs.md)

---

## Type Hints

### `AMXO`

**Type:** type_hint

**Context:** Type annotation: return Venue.AMXO
        if value

**Documentation:** See [databento/common/publishers.py](./publishers.py_docs.md)

---

### `ARCO`

**Type:** type_hint

**Context:** Type annotation: return Venue.ARCO
        if value

**Documentation:** See [databento/common/publishers.py](./publishers.py_docs.md)

---

### `ARCX`

**Type:** type_hint

**Context:** Type annotation: return Venue.ARCX
        if value

**Documentation:** See [databento/common/publishers.py](./publishers.py_docs.md)

---

### `ARCX_PILLAR`

**Type:** type_hint

**Context:** Type annotation: return Dataset.ARCX_PILLAR
        if value

**Documentation:** See [databento/common/publishers.py](./publishers.py_docs.md)

---

### `ARCX_PILLAR_ARCX`

**Type:** type_hint

**Context:** Type annotation: return Publisher.ARCX_PILLAR_ARCX
        if value

**Documentation:** See [databento/common/publishers.py](./publishers.py_docs.md)

---

### `ASMT`

**Type:** type_hint

**Context:** Type annotation: return Venue.ASMT
        if value

**Documentation:** See [databento/common/publishers.py](./publishers.py_docs.md)

---

### `ASPI`

**Type:** type_hint

**Context:** Type annotation: return Venue.ASPI
        if value

**Documentation:** See [databento/common/publishers.py](./publishers.py_docs.md)

---

### `ASPN`

**Type:** type_hint

**Context:** Type annotation: return Venue.ASPN
        if value

**Documentation:** See [databento/common/publishers.py](./publishers.py_docs.md)

---

### `BATO`

**Type:** type_hint

**Context:** Type annotation: return Venue.BATO
        if value

**Documentation:** See [databento/common/publishers.py](./publishers.py_docs.md)

---

### `BATS`

**Type:** type_hint

**Context:** Type annotation: return Venue.BATS
        if value

**Documentation:** See [databento/common/publishers.py](./publishers.py_docs.md)

---

### `BATS_PITCH`

**Type:** type_hint

**Context:** Type annotation: return Dataset.BATS_PITCH
        if value

**Documentation:** See [databento/common/publishers.py](./publishers.py_docs.md)

---

### `BATS_PITCH_BATS`

**Type:** type_hint

**Context:** Type annotation: return Publisher.BATS_PITCH_BATS
        if value

**Documentation:** See [databento/common/publishers.py](./publishers.py_docs.md)

---

### `BATY`

**Type:** type_hint

**Context:** Type annotation: return Venue.BATY
        if value

**Documentation:** See [databento/common/publishers.py](./publishers.py_docs.md)

---

### `BATY_PITCH`

**Type:** type_hint

**Context:** Type annotation: return Dataset.BATY_PITCH
        if value

**Documentation:** See [databento/common/publishers.py](./publishers.py_docs.md)

---

### `BATY_PITCH_BATY`

**Type:** type_hint

**Context:** Type annotation: return Publisher.BATY_PITCH_BATY
        if value

**Documentation:** See [databento/common/publishers.py](./publishers.py_docs.md)

---

### `C2OX`

**Type:** type_hint

**Context:** Type annotation: return Venue.C2OX
        if value

**Documentation:** See [databento/common/publishers.py](./publishers.py_docs.md)

---

### `DBEQ`

**Type:** type_hint

**Context:** Type annotation: return Venue.DBEQ
        if value

**Documentation:** See [databento/common/publishers.py](./publishers.py_docs.md)

---

### `DBEQ_BASIC`

**Type:** type_hint

**Context:** Type annotation: return Dataset.DBEQ_BASIC
        if value

**Documentation:** See [databento/common/publishers.py](./publishers.py_docs.md)

---

### `DBEQ_BASIC_DBEQ`

**Type:** type_hint

**Context:** Type annotation: return Publisher.DBEQ_BASIC_DBEQ
        if value

**Documentation:** See [databento/common/publishers.py](./publishers.py_docs.md)

---

### `DBEQ_BASIC_EPRL`

**Type:** type_hint

**Context:** Type annotation: return Publisher.DBEQ_BASIC_EPRL
        if value

**Documentation:** See [databento/common/publishers.py](./publishers.py_docs.md)

---

### `DBEQ_BASIC_IEXG`

**Type:** type_hint

**Context:** Type annotation: return Publisher.DBEQ_BASIC_IEXG
        if value

**Documentation:** See [databento/common/publishers.py](./publishers.py_docs.md)

---

### `DBEQ_BASIC_XCHI`

**Type:** type_hint

**Context:** Type annotation: return Publisher.DBEQ_BASIC_XCHI
        if value

**Documentation:** See [databento/common/publishers.py](./publishers.py_docs.md)

---

### `DBEQ_BASIC_XCIS`

**Type:** type_hint

**Context:** Type annotation: return Publisher.DBEQ_BASIC_XCIS
        if value

**Documentation:** See [databento/common/publishers.py](./publishers.py_docs.md)

---

### `EDGA`

**Type:** type_hint

**Context:** Type annotation: return Venue.EDGA
        if value

**Documentation:** See [databento/common/publishers.py](./publishers.py_docs.md)

---

### `EDGA_PITCH`

**Type:** type_hint

**Context:** Type annotation: return Dataset.EDGA_PITCH
        if value

**Documentation:** See [databento/common/publishers.py](./publishers.py_docs.md)

---

### `EDGA_PITCH_EDGA`

**Type:** type_hint

**Context:** Type annotation: return Publisher.EDGA_PITCH_EDGA
        if value

**Documentation:** See [databento/common/publishers.py](./publishers.py_docs.md)

---

### `EDGO`

**Type:** type_hint

**Context:** Type annotation: return Venue.EDGO
        if value

**Documentation:** See [databento/common/publishers.py](./publishers.py_docs.md)

---

### `EDGX`

**Type:** type_hint

**Context:** Type annotation: return Venue.EDGX
        if value

**Documentation:** See [databento/common/publishers.py](./publishers.py_docs.md)

---

### `EDGX_PITCH`

**Type:** type_hint

**Context:** Type annotation: return Dataset.EDGX_PITCH
        if value

**Documentation:** See [databento/common/publishers.py](./publishers.py_docs.md)

---

### `EDGX_PITCH_EDGX`

**Type:** type_hint

**Context:** Type annotation: return Publisher.EDGX_PITCH_EDGX
        if value

**Documentation:** See [databento/common/publishers.py](./publishers.py_docs.md)

---

### `EMLD`

**Type:** type_hint

**Context:** Type annotation: return Venue.EMLD
        if value

**Documentation:** See [databento/common/publishers.py](./publishers.py_docs.md)

---

### `EPRL`

**Type:** type_hint

**Context:** Type annotation: return Venue.EPRL
        if value

**Documentation:** See [databento/common/publishers.py](./publishers.py_docs.md)

---

### `EPRL_DOM`

**Type:** type_hint

**Context:** Type annotation: return Dataset.EPRL_DOM
        if value

**Documentation:** See [databento/common/publishers.py](./publishers.py_docs.md)

---

### `EPRL_DOM_EPRL`

**Type:** type_hint

**Context:** Type annotation: return Publisher.EPRL_DOM_EPRL
        if value

**Documentation:** See [databento/common/publishers.py](./publishers.py_docs.md)

---

### `EQUS`

**Type:** type_hint

**Context:** Type annotation: return Venue.EQUS
        if value

**Documentation:** See [databento/common/publishers.py](./publishers.py_docs.md)

---

### `EQUS_ALL`

**Type:** type_hint

**Context:** Type annotation: return Dataset.EQUS_ALL
        if value

**Documentation:** See [databento/common/publishers.py](./publishers.py_docs.md)

---

### `EQUS_ALL_ARCX`

**Type:** type_hint

**Context:** Type annotation: return Publisher.EQUS_ALL_ARCX
        if value

**Documentation:** See [databento/common/publishers.py](./publishers.py_docs.md)

---

### `EQUS_ALL_BATS`

**Type:** type_hint

**Context:** Type annotation: return Publisher.EQUS_ALL_BATS
        if value

**Documentation:** See [databento/common/publishers.py](./publishers.py_docs.md)

---

### `EQUS_ALL_BATY`

**Type:** type_hint

**Context:** Type annotation: return Publisher.EQUS_ALL_BATY
        if value

**Documentation:** See [databento/common/publishers.py](./publishers.py_docs.md)

---

### `EQUS_ALL_EDGA`

**Type:** type_hint

**Context:** Type annotation: return Publisher.EQUS_ALL_EDGA
        if value

**Documentation:** See [databento/common/publishers.py](./publishers.py_docs.md)

---

### `EQUS_ALL_EDGX`

**Type:** type_hint

**Context:** Type annotation: return Publisher.EQUS_ALL_EDGX
        if value

**Documentation:** See [databento/common/publishers.py](./publishers.py_docs.md)

---

### `EQUS_ALL_EPRL`

**Type:** type_hint

**Context:** Type annotation: return Publisher.EQUS_ALL_EPRL
        if value

**Documentation:** See [databento/common/publishers.py](./publishers.py_docs.md)

---

### `EQUS_ALL_EQUS`

**Type:** type_hint

**Context:** Type annotation: return Publisher.EQUS_ALL_EQUS
        if value

**Documentation:** See [databento/common/publishers.py](./publishers.py_docs.md)

---

### `EQUS_ALL_FINC`

**Type:** type_hint

**Context:** Type annotation: return Publisher.EQUS_ALL_FINC
        if value

**Documentation:** See [databento/common/publishers.py](./publishers.py_docs.md)

---

### `EQUS_ALL_FINN`

**Type:** type_hint

**Context:** Type annotation: return Publisher.EQUS_ALL_FINN
        if value

**Documentation:** See [databento/common/publishers.py](./publishers.py_docs.md)

---

### `EQUS_ALL_FINY`

**Type:** type_hint

**Context:** Type annotation: return Publisher.EQUS_ALL_FINY
        if value

**Documentation:** See [databento/common/publishers.py](./publishers.py_docs.md)

---

### `EQUS_ALL_IEXG`

**Type:** type_hint

**Context:** Type annotation: return Publisher.EQUS_ALL_IEXG
        if value

**Documentation:** See [databento/common/publishers.py](./publishers.py_docs.md)

---

### `EQUS_ALL_LTSE`

**Type:** type_hint

**Context:** Type annotation: return Publisher.EQUS_ALL_LTSE
        if value

**Documentation:** See [databento/common/publishers.py](./publishers.py_docs.md)

---

### `EQUS_ALL_MEMX`

**Type:** type_hint

**Context:** Type annotation: return Publisher.EQUS_ALL_MEMX
        if value

**Documentation:** See [databento/common/publishers.py](./publishers.py_docs.md)

---

### `EQUS_ALL_XASE`

**Type:** type_hint

**Context:** Type annotation: return Publisher.EQUS_ALL_XASE
        if value

**Documentation:** See [databento/common/publishers.py](./publishers.py_docs.md)

---

### `EQUS_ALL_XBOS`

**Type:** type_hint

**Context:** Type annotation: return Publisher.EQUS_ALL_XBOS
        if value

**Documentation:** See [databento/common/publishers.py](./publishers.py_docs.md)

---

### `EQUS_ALL_XCHI`

**Type:** type_hint

**Context:** Type annotation: return Publisher.EQUS_ALL_XCHI
        if value

**Documentation:** See [databento/common/publishers.py](./publishers.py_docs.md)

---

### `EQUS_ALL_XCIS`

**Type:** type_hint

**Context:** Type annotation: return Publisher.EQUS_ALL_XCIS
        if value

**Documentation:** See [databento/common/publishers.py](./publishers.py_docs.md)

---

### `EQUS_ALL_XNAS`

**Type:** type_hint

**Context:** Type annotation: return Publisher.EQUS_ALL_XNAS
        if value

**Documentation:** See [databento/common/publishers.py](./publishers.py_docs.md)

---

### `EQUS_ALL_XNYS`

**Type:** type_hint

**Context:** Type annotation: return Publisher.EQUS_ALL_XNYS
        if value

**Documentation:** See [databento/common/publishers.py](./publishers.py_docs.md)

---

### `EQUS_ALL_XPSX`

**Type:** type_hint

**Context:** Type annotation: return Publisher.EQUS_ALL_XPSX
        if value

**Documentation:** See [databento/common/publishers.py](./publishers.py_docs.md)

---

### `EQUS_MINI`

**Type:** type_hint

**Context:** Type annotation: return Dataset.EQUS_MINI
        if value

**Documentation:** See [databento/common/publishers.py](./publishers.py_docs.md)

---

### `EQUS_MINI_EQUS`

**Type:** type_hint

**Context:** Type annotation: return Publisher.EQUS_MINI_EQUS
        if value

**Documentation:** See [databento/common/publishers.py](./publishers.py_docs.md)

---

### `EQUS_PLUS`

**Type:** type_hint

**Context:** Type annotation: return Dataset.EQUS_PLUS
        if value

**Documentation:** See [databento/common/publishers.py](./publishers.py_docs.md)

---

### `EQUS_PLUS_EPRL`

**Type:** type_hint

**Context:** Type annotation: return Publisher.EQUS_PLUS_EPRL
        if value

**Documentation:** See [databento/common/publishers.py](./publishers.py_docs.md)

---

### `EQUS_PLUS_EQUS`

**Type:** type_hint

**Context:** Type annotation: return Publisher.EQUS_PLUS_EQUS
        if value

**Documentation:** See [databento/common/publishers.py](./publishers.py_docs.md)

---

### `EQUS_PLUS_FINC`

**Type:** type_hint

**Context:** Type annotation: return Publisher.EQUS_PLUS_FINC
        if value

**Documentation:** See [databento/common/publishers.py](./publishers.py_docs.md)

---

### `EQUS_PLUS_FINN`

**Type:** type_hint

**Context:** Type annotation: return Publisher.EQUS_PLUS_FINN
        if value

**Documentation:** See [databento/common/publishers.py](./publishers.py_docs.md)

---

### `EQUS_PLUS_FINY`

**Type:** type_hint

**Context:** Type annotation: return Publisher.EQUS_PLUS_FINY
        if value

**Documentation:** See [databento/common/publishers.py](./publishers.py_docs.md)

---

### `EQUS_PLUS_IEXG`

**Type:** type_hint

**Context:** Type annotation: return Publisher.EQUS_PLUS_IEXG
        if value

**Documentation:** See [databento/common/publishers.py](./publishers.py_docs.md)

---

### `EQUS_PLUS_XCHI`

**Type:** type_hint

**Context:** Type annotation: return Publisher.EQUS_PLUS_XCHI
        if value

**Documentation:** See [databento/common/publishers.py](./publishers.py_docs.md)

---

### `EQUS_PLUS_XCIS`

**Type:** type_hint

**Context:** Type annotation: return Publisher.EQUS_PLUS_XCIS
        if value

**Documentation:** See [databento/common/publishers.py](./publishers.py_docs.md)

---

### `EQUS_PLUS_XNAS`

**Type:** type_hint

**Context:** Type annotation: return Publisher.EQUS_PLUS_XNAS
        if value

**Documentation:** See [databento/common/publishers.py](./publishers.py_docs.md)

---

### `EQUS_PLUS_XNYS`

**Type:** type_hint

**Context:** Type annotation: return Publisher.EQUS_PLUS_XNYS
        if value

**Documentation:** See [databento/common/publishers.py](./publishers.py_docs.md)

---

### `EQUS_SUMMARY`

**Type:** type_hint

**Context:** Type annotation: return Dataset.EQUS_SUMMARY
        if value

**Documentation:** See [databento/common/publishers.py](./publishers.py_docs.md)

---

### `EQUS_SUMMARY_EQUS`

**Type:** type_hint

**Context:** Type annotation: return Publisher.EQUS_SUMMARY_EQUS
        if value

**Documentation:** See [databento/common/publishers.py](./publishers.py_docs.md)

---

### `FINC`

**Type:** type_hint

**Context:** Type annotation: return Venue.FINC
        if value

**Documentation:** See [databento/common/publishers.py](./publishers.py_docs.md)

---

### `FINN`

**Type:** type_hint

**Context:** Type annotation: return Venue.FINN
        if value

**Documentation:** See [databento/common/publishers.py](./publishers.py_docs.md)

---

### `FINN_NLS`

**Type:** type_hint

**Context:** Type annotation: return Dataset.FINN_NLS
        if value

**Documentation:** See [databento/common/publishers.py](./publishers.py_docs.md)

---

### `FINY`

**Type:** type_hint

**Context:** Type annotation: return Venue.FINY
        if value

**Documentation:** See [databento/common/publishers.py](./publishers.py_docs.md)

---

### `FINY_TRADES`

**Type:** type_hint

**Context:** Type annotation: return Dataset.FINY_TRADES
        if value

**Documentation:** See [databento/common/publishers.py](./publishers.py_docs.md)

---

### `GLBX`

**Type:** type_hint

**Context:** Type annotation: return Venue.GLBX
        if value

**Documentation:** See [databento/common/publishers.py](./publishers.py_docs.md)

---

### `GLBX_MDP3`

**Type:** type_hint

**Context:** Type annotation: return Dataset.GLBX_MDP3
        if value

**Documentation:** See [databento/common/publishers.py](./publishers.py_docs.md)

---

### `GLBX_MDP3_GLBX`

**Type:** type_hint

**Context:** Type annotation: return Publisher.GLBX_MDP3_GLBX
        if value

**Documentation:** See [databento/common/publishers.py](./publishers.py_docs.md)

---

### `GMNI`

**Type:** type_hint

**Context:** Type annotation: return Venue.GMNI
        if value

**Documentation:** See [databento/common/publishers.py](./publishers.py_docs.md)

---

### `IEXG`

**Type:** type_hint

**Context:** Type annotation: return Venue.IEXG
        if value

**Documentation:** See [databento/common/publishers.py](./publishers.py_docs.md)

---

### `IEXG_TOPS`

**Type:** type_hint

**Context:** Type annotation: return Dataset.IEXG_TOPS
        if value

**Documentation:** See [databento/common/publishers.py](./publishers.py_docs.md)

---

### `IEXG_TOPS_IEXG`

**Type:** type_hint

**Context:** Type annotation: return Publisher.IEXG_TOPS_IEXG
        if value

**Documentation:** See [databento/common/publishers.py](./publishers.py_docs.md)

---

### `IFEU`

**Type:** type_hint

**Context:** Type annotation: return Venue.IFEU
        if value

**Documentation:** See [databento/common/publishers.py](./publishers.py_docs.md)

---

### `IFEU_IMPACT`

**Type:** type_hint

**Context:** Type annotation: return Dataset.IFEU_IMPACT
        if value

**Documentation:** See [databento/common/publishers.py](./publishers.py_docs.md)

---

### `IFEU_IMPACT_IFEU`

**Type:** type_hint

**Context:** Type annotation: return Publisher.IFEU_IMPACT_IFEU
        if value

**Documentation:** See [databento/common/publishers.py](./publishers.py_docs.md)

---

### `IFEU_IMPACT_XOFF`

**Type:** type_hint

**Context:** Type annotation: return Publisher.IFEU_IMPACT_XOFF
        if value

**Documentation:** See [databento/common/publishers.py](./publishers.py_docs.md)

---

### `IFLL`

**Type:** type_hint

**Context:** Type annotation: return Venue.IFLL
        if value

**Documentation:** See [databento/common/publishers.py](./publishers.py_docs.md)

---

### `IFLL_IMPACT`

**Type:** type_hint

**Context:** Type annotation: return Dataset.IFLL_IMPACT
        if value

**Documentation:** See [databento/common/publishers.py](./publishers.py_docs.md)

---

### `IFLL_IMPACT_IFLL`

**Type:** type_hint

**Context:** Type annotation: return Publisher.IFLL_IMPACT_IFLL
        if value

**Documentation:** See [databento/common/publishers.py](./publishers.py_docs.md)

---

### `IFLL_IMPACT_XOFF`

**Type:** type_hint

**Context:** Type annotation: return Publisher.IFLL_IMPACT_XOFF
        if value

**Documentation:** See [databento/common/publishers.py](./publishers.py_docs.md)

---

### `IFUS`

**Type:** type_hint

**Context:** Type annotation: return Venue.IFUS
        if value

**Documentation:** See [databento/common/publishers.py](./publishers.py_docs.md)

---

### `IFUS_IMPACT`

**Type:** type_hint

**Context:** Type annotation: return Dataset.IFUS_IMPACT
        if value

**Documentation:** See [databento/common/publishers.py](./publishers.py_docs.md)

---

### `IFUS_IMPACT_IFUS`

**Type:** type_hint

**Context:** Type annotation: return Publisher.IFUS_IMPACT_IFUS
        if value

**Documentation:** See [databento/common/publishers.py](./publishers.py_docs.md)

---

### `IFUS_IMPACT_XOFF`

**Type:** type_hint

**Context:** Type annotation: return Publisher.IFUS_IMPACT_XOFF
        if value

**Documentation:** See [databento/common/publishers.py](./publishers.py_docs.md)

---

### `LTSE`

**Type:** type_hint

**Context:** Type annotation: return Venue.LTSE
        if value

**Documentation:** See [databento/common/publishers.py](./publishers.py_docs.md)

---

### `MCRY`

**Type:** type_hint

**Context:** Type annotation: return Venue.MCRY
        if value

**Documentation:** See [databento/common/publishers.py](./publishers.py_docs.md)

---

### `MEMX`

**Type:** type_hint

**Context:** Type annotation: return Venue.MEMX
        if value

**Documentation:** See [databento/common/publishers.py](./publishers.py_docs.md)

---

### `MEMX_MEMOIR`

**Type:** type_hint

**Context:** Type annotation: return Dataset.MEMX_MEMOIR
        if value

**Documentation:** See [databento/common/publishers.py](./publishers.py_docs.md)

---

### `MEMX_MEMOIR_MEMX`

**Type:** type_hint

**Context:** Type annotation: return Publisher.MEMX_MEMOIR_MEMX
        if value

**Documentation:** See [databento/common/publishers.py](./publishers.py_docs.md)

---

