# RPI Storage demo

A demonstration site for Rental Properties, Inc. storage lots in Berkeley County. It is not the live site at rpistoragewv.com.

Open units, the door maps, and reservation confirmations are examples. Rates follow the published size prices already on file. Nothing submitted here is held or sent.

## Run

```bash
python3 scripts/build_inventory.py
hugo server
```

Production build:

```bash
hugo --minify
```

Output goes to `public/`.

## Cloudflare Pages

- Build command: `hugo --minify`
- Output directory: `public`
- Environment: `HUGO_VERSION=0.170.1`

Do not attach this project to rpistoragewv.com. It is a preview on its own pages.dev address.
