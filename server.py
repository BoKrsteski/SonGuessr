from flask import Flask, render_template
import spotipy
from spotipy.oauth2 import SpotifyOAuth
import os
from dotenv import load_dotenv

load_dotenv()

redirectUri=os.getenv("SPOTI_CALLBACK")
clientId=os.getenv("SPOTI_CLIENT_ID")
scope=os.getenv("SCOPE")

authURL = f"https://accounts.spotify.com/authorize?response_type=code&client_id={clientId}&scope={scope}&redirect_uri={redirectUri}"

print(authURL)

app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html", url = authURL)



if __name__ == "__main__":
    app.run(debug=True, port=5000)