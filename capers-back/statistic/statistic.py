from flask import Blueprint
from .statistic_common import StatisticCommonApi
from .statistic_item import StatisticItemApi

statistic = Blueprint("statistic", __name__)
statistic.add_url_rule("/", view_func=StatisticCommonApi.as_view(f"statistic_list"))
statistic.add_url_rule("/<entity_name>", view_func=StatisticItemApi.as_view(f"statistic_item"))
