# User Profile Card Generator

A Flask web application that accepts a user's **name**, **bio**, and **image URL** via `fetch()` JSON POST requests, validates the input on the server, and renders a formatted profile card safely without HTML injection.

## Project Structure

```text
user_profile_card_generator/
├── app.py
├── requirements.txt
├── README.md
├── templates/
│   └── index.html
└── static/
    └── style.css
```

## Setup Steps

1. **Extract or clone the repository** and open a terminal inside the project directory:
   ```bash
   cd user_profile_card_generator
   ```

2. **Create and activate a virtual environment**:
   ```bash
   python -m venv .venv
   # Windows:
   .venv\Scripts\activate
   # macOS/Linux:
   source .venv/bin/activate
   ```

3. **Install dependencies**:
   ```bash
   python -m pip install -r requirements.txt
   ```

## Run Steps

1. **Start the Flask server**:
   ```bash
   python app.py
   ```

2. **Open the application**:
   Navigate to `http://127.0.0.1:5000` in your browser.

3. **Test valid and invalid submissions**:
   - **Valid submission:** Enter a name, a bio (up to 250 characters, including literal HTML like `<b>hi</b>`), and an `https://` image URL, then click **Generate Profile Card**.
   - **Invalid submission:** Submit an empty field, a bio over 250 characters, or an image URL not starting with `https://` to verify the server returns HTTP `400` with a clear error message.

## API Endpoint

- `POST /profile`
  - **Request JSON:** `{ "name": "...", "bio": "...", "image_url": "https://..." }`
  - **Success (`200`):** Returns sanitized/trimmed JSON fields `{ "name", "bio", "image_url" }`.
  - **Validation Error (`400`):** Returns `{ "error": "..." }` when required fields are blank, bio exceeds 250 characters, or `image_url` does not start with `https://`.

## Screenshots

Add screenshots of a valid submission and an invalid submission before pushing to GitHub:

```markdown
### Valid Submission
![Valid Profile Card Submission](valid_submission.png)

### Invalid Submission (400 Error)
![Invalid Profile Card Submission](invalid_submission.png)
```
