import sqlite3
from flask import Flask, jsonify, render_template, request

app = Flask(__name__)
DB_NAME = "schemesathi.db"


def get_db_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/categories", methods=["GET"])
def get_categories():
    conn = get_db_connection()
    rows = conn.execute(
        """
        SELECT category, COUNT(*) AS total
        FROM schemes
        WHERE state = 'Telangana'
        GROUP BY category
        ORDER BY category ASC
        """
    ).fetchall()
    conn.close()
    return jsonify({"categories": [dict(r) for r in rows]})


@app.route("/api/match-schemes", methods=["POST"])
def match_schemes():
    data = request.get_json() or {}

    state = data.get("state", "Telangana")
    categories = data.get("categories", [])
    query_text = (data.get("query") or "").strip().lower()
    age = int(data.get("age", 0) or 0)
    income = int(data.get("income", 0) or 0)
    gender = data.get("gender", "All")
    caste = data.get("caste", "All")
    occupation = data.get("occupation", "All")
    area_type = data.get("area_type", "All")
    is_pwd = bool(data.get("is_pwd", False))
    strict_eligibility = bool(data.get("strict_eligibility", True))

    conn = get_db_connection()
    sql = "SELECT * FROM schemes WHERE state = ?"
    params = [state]

    if strict_eligibility:
        sql += " AND min_age <= ? AND max_age >= ? AND max_income >= ?"
        params.extend([age, age, income])

    if categories:
        placeholders = ",".join(["?"] * len(categories))
        sql += f" AND category IN ({placeholders})"
        params.extend(categories)

    rows = conn.execute(sql, params).fetchall()
    conn.close()

    matched = []
    for row in rows:
        if strict_eligibility:
            if row["gender"] != "All" and gender != "All" and row["gender"] != gender:
                continue
            if row["caste"] != "All" and caste != "All":
                allowed = [c.strip() for c in row["caste"].split(",")]
                if caste not in allowed:
                    continue
            if row["occupation"] != "All" and occupation != "All" and row["occupation"] != occupation:
                continue
            if row["area_type"] != "All" and area_type != "All" and row["area_type"] != area_type:
                continue
            if row["pwd_only"] == 1 and not is_pwd:
                continue

        if query_text:
            haystack = " ".join(
                [
                    row["name"] or "",
                    row["category"] or "",
                    row["department"] or "",
                    row["description"] or "",
                    row["benefits"] or "",
                ]
            ).lower()
            if query_text not in haystack:
                continue

        matched.append(dict(row))

    return jsonify({"count": len(matched), "schemes": matched})


@app.route("/health")
def health():
    return jsonify({"status": "ok"}), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001, debug=True)