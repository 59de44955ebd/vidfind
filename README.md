# vidfind

**Update**  
As of Nov. 2026 `vidsrc` has unfortunately switched to protected HLS streaming that makes it impossible to play found movies in external media players. `vidfind` therefor now can only be used to play movies directly, the CLI has been updated accordingly.

---

`vidfind` is a command line tool for Windows 11 that allows to find and play online movies via their [IMDb](https://en.wikipedia.org/wiki/IMDb)-ID.

It is based on [Microsoft Edge WebView2](https://developer.microsoft.com/en-us/microsoft-edge/webview2) and the `vidsrc` API and written in Python.

## Usage

```
Usage:

vidfind imdb-id
vidfind "some movie title"
vidfind --query "some movie title"
```

If the first argument does not start with "tt", it's instead interpreted as movie title/search string, and the first matching result in the IMDb database, if any, is used. Since movie titles are usually not unique, it's preferrable to specify an IMDb-ID. However, you can increase the chance that the first result is the correct one by appending the movie's year of release to the search string.

If you don't know the IMDb-ID of a movie yet, you can use `--query "..."` to search for movies at IMDb by title. vidfind will print a list of the found results and exit.

### Examples

#### Find a movie with specified IMDb-ID and and play it: 
```
vidfind tt0083658
```

#### Find a movie by title (and year of release) and play it:
```
vidfind "blade runner 1982"
```
Result:
![](screenshots/play.png)

#### Query movies in the IMDb database:
```
vidfind --query "blade runner"

tt0083658       "Blade Runner"          1982
tt1856101       "Blade Runner 2049"     2017
```
