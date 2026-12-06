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

sp_auth = SpotifyOAuth(client_id=clientId,client_secret=clientSecret,redirect_uri=redirectUri,scope=scope)

app = Flask(__name__)
app.secret_key = os.getenv("FLASK_SECRETKEY")

@app.route("/")
def index():
    return render_template("index.html", url = authURL)

@app.route("/letsgo")
def letsgo():
    code= request.args.get("code")
    if not code:
        return render_template("errpage.html",error = "authentification failed!")
    try:
        

        token_info = sp_auth.get_access_token(code)
        access_token = token_info["access_token"]
        refresh_token = token_info.get("refresh_token")
        session["token"] = access_token
        if refresh_token:
            session["spotify_refresh_token"] = refresh_token

        sp = spotipy.Spotify(auth_manager=sp_auth)
        me = sp.current_user()
        playlists=sp.current_user_playlists()
    except Exception as e:
        return render_template("errpage.html",error=str(e))
    return render_template("confirm.html",name=me["display_name"],playlists=playlists)

@app.route("/playlists")
def getplaylists():
    if session["token"]:
        return

if __name__ == "__main__":
    app.run(debug=True, port=5000)