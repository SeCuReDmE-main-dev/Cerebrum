# NeuUuR Bridge Contract

This document records the minimal adapter boundary between Cerebrum and the NeuUuR-o / HippoRAG bridge.

## Purpose

- Keep Cerebrum as the upstream RethinkDB base.
- Expose a stable, non-disruptive adapter for external orchestration.
- Keep MindsDB usage explicit and engine-based, not implicit.

## Canonical tables

- `hearing_memory`
- `hearing_timestamps`
- `language_memory`
- `language_timestamps`
- `vision_memory`
- `vision_timestamps`
- `crossmodal_mappings`

## MindsDB contract

- Engine: `statsforecast`
- Model: `AutoARIMA`
- Engine bootstrap: `CREATE ML_ENGINE statsforecast FROM statsforecast;`
- Model bootstrap: use a `CREATE MODEL ... USING ENGINE = 'statsforecast';` contract over the upstream series table.

## Adapter location

- `cerebrum/bridge_contract.py`

The adapter is intentionally read-only: it describes the bridge contract and the expected projection targets without changing the legacy Cerebrum startup path.
