"""Chạy module Người bán (Flask): python run.py  ->  http://127.0.0.1:5000/sell/"""
from bookstore import create_app

if __name__ == "__main__":
    create_app().run(debug=True)
