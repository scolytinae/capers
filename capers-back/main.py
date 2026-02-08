from flask import Flask
from statistic.statistic import statistic

app = Flask(__name__)

app = Flask(__name__)
app.config.from_object('yourapplication.default_settings')
app.config.from_envvar('YOURAPPLICATION_SETTINGS')

app.url_map.strict_slashes = False
app.register_blueprint(statistic, url_prefix="/statistic")

if __name__ == "__main__":
    app.run()
