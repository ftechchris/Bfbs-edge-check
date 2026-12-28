# Broadcast Edge Check

Small utility for checking availability of HLS broadcast endpoints.

Originally created for validating stream availability during edge and CDN
changes. It performs a lightweight request against each configured HLS
manifest and reports response time and status.

## Usage

```bash
pip install -r requirements.txt
python src/check_streams.py
```

Stream endpoints are configured in `config/streams.json`.

## Docker

```bash
docker build -t broadcast-edge-check .
docker run --rm broadcast-edge-check
```

## Notes

This utility only validates manifest availability. It does not download or
analyse media segments.
