from flask import Flask, render_template, request
import spotipy
from spotipy.oauth2 import SpotifyOAuth
import os
from dotenv import load_dotenv

load_dotenv()

redirectUri=os.getenv("SPOTI_CALLBACK")
clientId=os.getenv("SPOTI_CLIENT_ID")
scope=os.getenv("SCOPE")
clientSecret=os.getenv("CLIENT_SECRET")

authURL = f"https://accounts.spotify.com/authorize?response_type=code&client_id={clientId}&scope={scope}&redirect_uri={redirectUri}"

print(authURL)

app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html", url = authURL)

@app.route("/letsgo")
def letsgo():
    code= request.args.get("code")
    if not code:
        return render_template("errpage.html",error = "authentification failed!")
    sp_auth = SpotifyOAuth(client_id=clientId,client_secret=clientSecret,redirect_uri=redirectUri,scope=scope)
    sp_auth.get_access_token(code)
    sp = spotipy.Spotify(auth_manager=sp_auth)
    me = sp.current_user()
    return render_template("confirm.html",name=me["display_name"])


if __name__ == "__main__":
    app.run(debug=True, port=5000)