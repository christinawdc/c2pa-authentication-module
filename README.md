# C2PA Authentication Module

This module checks whether an image or video contains a C2PA manifest and verifies its authenticity.

## Requirements
- Rust
- c2patool
- Python 3.x

> Make sure `c2patool` is installed and accessible from your terminal.

---

## Project Structure
```
C2PA-Authentication/
├── sample_media/
│   └── images/
├── manifests/
│   └── manifest.json
└── src/
    ├── main.py
    └── c2pa_checker.py

```

---

## Usage

### Step 1: Add Image

Add the image you want to sign inside:

sample_media/images/


For example:
sample_media/images/realimage1.jpg


---

### Step 2: Sign the Image Using C2PA Tool

Run the following command to attach a C2PA manifest to the image:

```bash
c2patool sample_media/images/realimage1.jpg \
  --manifest manifests/manifest.json \
  --output sample_media/images/signed1.jpg \
  --force
```

Replace realimage1.jpg with your original image filename.

Replace signed1.jpg with your desired output filename.

This will generate a signed image with the C2PA manifest embedded.

---

### Step 3: Run the Authentication Module
Run the Python module:
```bash
python src/main.py
```
When prompted, enter the path of the signed image. 

Example:
```bash
sample_media/images/signed1.jpg
```


The module will verify whether the image contains a valid C2PA manifest.

