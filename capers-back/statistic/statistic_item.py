from flask.views import MethodView
from flask import jsonify

from datetime import datetime

class StatisticItemApi(MethodView):
    def __init__(self):
        self.item = {
            "name": "firstdb",
            "type": "postgresql",
            "version": "17.5",
            "last-check-timestamp": datetime.now(),
            "connected": True
        }

    def get(self, entity_name):
        return jsonify(self.item)
        
