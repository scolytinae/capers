from flask import jsonify
from flask.views import MethodView

from datetime import datetime

class StatisticCommonApi(MethodView) :
    def __init__(self):
        self.databases = [
            {
                "name": "firstdb",
                "type": "postgresql",
                "version": "17.5",
                "last-check-timestamp": datetime.now(),
                "connected": True
            },
            {
                "name": "seconddb",
                "type": "postgresql",
                "version": "17.5",
                "last-check-timestamp": datetime.now(),
                "connected": False
            }
        ]

    def get(self):
        print("Hell")
        return jsonify(self.databases)


