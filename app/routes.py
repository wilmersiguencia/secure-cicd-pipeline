
from flask import Blueprint, jsonify

main = Blueprint("main", __name__)


@main.route("/", methods=["GET"])
def index():
    return jsonify({
        "application": "Secure Demo API",
        "description": "DevSecOps CI/CD Security Demonstration",
        "status": "running"
    })


@main.route("/health", methods=["GET"])
def health():
    return jsonify({
        "status": "healthy"
    })


@main.route("/api/info", methods=["GET"])
def api_info():
    return jsonify({
        "name": "Secure Demo API",
        "version": "1.0.0",
        "environment": "development"
    })
