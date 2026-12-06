from flask import Flask, render_template, request, session
import spotipy
from spotipy.oauth2 import SpotifyOAuth
import os
from dotenv import load_dotenv

load_dotenv()

URL = "http://127.0.0.1:5000"

redirectUri=URL+"/letsgo"
clientId=os.getenv("SPOTI_CLIENT_ID")
scope=os.getenv("SCOPE")
clientSecret=os.getenv("CLIENT_SECRET")

authURL = f"https://accounts.spotify.com/authorize?response_type=code&client_id={clientId}&scope={scope}&redirect_uri={redirectUri}"

print(authURL)

sp_auth = SpotifyOAuth(client_id=clientId,client_secret=clientSecret,redirect_uri=redirectUri,scope=scope)

app = Flask(__name__)
app.secret_key = os.getenv("FLASK_SECRETKEY")

def error(error):
    return render_template("errpage.html",url=URL,error=error)

class userconnection:
    def __init__(self):
        self.exception = None
        try:
            token = session["token"]
            if not token:
                token = session["refresh_token"]
                if not token:
                    return error("invalid session! please sign in again.")
        except Exception as e:
            self.exception = e
        else:
            self.sp = spotipy.Spotify(auth_manager=sp_auth,auth=token)
            self.me = self.sp.current_user()


@app.route("/")
def index():
    return render_template("index.html", url = authURL)

@app.route("/letsgo")
def letsgo():
    code= request.args.get("code")
    if not code:
        return error("authentification failed!")
    try:
        

        token_info = sp_auth.get_access_token(code)
        access_token = token_info["access_token"]
        refresh_token = token_info.get("refresh_token")
        session["token"] = access_token
        if refresh_token:
            session["refresh_token"] = refresh_token

        sp = spotipy.Spotify(auth_manager=sp_auth)
        me = sp.current_user()
    except Exception as e:
        return error(str(e))
    return render_template("confirm.html",name=me["display_name"],url=URL)

@app.route("/playlists")
def getplaylists():
    user = userconnection()
    if user.exception is not None:
        return error(user.exception)
    userplaylists= user.sp.current_user_playlists()
    print(user.sp.current_user_playlists(limit=1))   
    return render_template("listplaylists.html",playlists=userplaylists,name=user.me["display_name"],url=URL)

@app.route("/selectplaylist")
def selectplaylist():
    playlist = request.args.get("playlist")
    user = userconnection()
    if user.exception is not None:
        return error(user.exception)
    if playlist is None:
        return error("no playlist to select provided!")
    return #for now

@app.errorhandler(404)
def not_found(error):
    return render_template("404.html",url=URL,error=error)

if __name__ == "__main__":
    app.run(debug=True, port=5000)
    #app.run(host='0.0.0.0', port=5000)