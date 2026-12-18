
import os
import requests

from flask import Flask, render_template, request

app = Flask(__name__)

API_BASE_URL = os.getenv(
    "API_BASE_URL",
    "http://backend:8000/api/v1"
)


def search_api(endpoint, query, extra_params=None):
    params = {
        "q": query,
        "page": 1,
        "page_size": 10
    }

    if extra_params:
        params.update(extra_params)

    try:
        response = requests.get(
            f"{API_BASE_URL}/{endpoint}",
            params=params,
            timeout=5
        )
        response.raise_for_status()

        result = response.json()

        return {
            "items": result.get("data", []),
            "total": result.get("meta", {}).get("total", 0),
            "error": None
        }

    except requests.RequestException:
        app.logger.exception(
            "Ошибка запроса к API: %s", endpoint
        )

        return {
            "items": [],
            "total": 0,
            "error": "Не удалось получить данные от сервера."
        }


@app.route("/")
def index():
    query = request.args.get("q", "").strip()

    results = {}

    if query:
        results = {
            "events": search_api(
                "events",
                query,
                {"include": "venue,artist"}
            ),
            "artists": search_api("artists", query),
            "venues": search_api("venues", query),
            "series": search_api("series", query)
        }

    return render_template(
        "index.html",
        query=query,
        results=results
    )


if __name__ == "__main__":
    app.run(debug=True)
