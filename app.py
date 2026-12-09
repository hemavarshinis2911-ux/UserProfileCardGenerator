from flask import Flask, jsonify, render_template, request

app = Flask(__name__)

MAX_NAME_LENGTH = 80
MAX_BIO_LENGTH = 250


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/profile", methods=["POST"])
def create_profile():
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify({"error": "Invalid JSON payload."}), 400

    raw_name = data.get("name")
    raw_bio = data.get("bio")
    raw_image_url = data.get("image_url")

    if not isinstance(raw_name, str) or not raw_name.strip():
        return jsonify({"error": "Name is required."}), 400

    if not isinstance(raw_bio, str) or not raw_bio.strip():
        return jsonify({"error": "Bio is required."}), 400

    if not isinstance(raw_image_url, str) or not raw_image_url.strip():
        return jsonify({"error": "Image URL is required."}), 400

    name = raw_name.strip()
    bio = raw_bio.strip()
    image_url = raw_image_url.strip()

    if len(name) > MAX_NAME_LENGTH:
        return jsonify({"error": f"Name must be {MAX_NAME_LENGTH} characters or fewer."}), 400

    if len(bio) > MAX_BIO_LENGTH:
        return jsonify({"error": f"Bio must be {MAX_BIO_LENGTH} characters or fewer (currently {len(bio)})."}), 400

    if not image_url.startswith("https://") or len(image_url) <= len("https://") or " " in image_url:
        return jsonify({"error": "Image URL must start with https:// and be a valid URL."}), 400

    return jsonify(
        {
            "name": name,
            "bio": bio,
            "image_url": image_url,
        }
    ), 200


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
