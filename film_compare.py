# Homework 5.1 – Set operations with TMDB people credits
# Python 3 only. Keep it simple.

import os
import sys
import requests

API_KEY = os.getenv("TMDB_KEY")  # set this in your environment

BASE = "https://api.themoviedb.org/3"

def explain_how_to_find_id():
    print("How to find an actor id on TMDB:")
    print("1) Go to https://www.themoviedb.org/ and search the person.")
    print("2) Open their profile page.")
    print("3) The number in the URL /person/<ID>-name is the actor id (e.g., 4724 for Kevin Bacon).")
    print()

def fetch_actor_movies(actor_id, min_year=None):
    """
    Use /person/{id}/movie_credits to get an actor's cast movies.
    Return a Python set of movie titles. The comparison uses only set ops.
    """
    url = f"{BASE}/person/{actor_id}/movie_credits"
    params = {"api_key": API_KEY}
    r = requests.get(url, params=params, timeout=20)
    r.raise_for_status()
    data = r.json()

    titles = set()
    for item in data.get("cast", []):
        title = (item.get("title") or item.get("original_title") or "").strip()
        date = item.get("release_date") or ""
        if not title:
            continue
        if min_year:
            # loosen/tighten with a year floor if you want
            if len(date) >= 4:
                try:
                    if int(date[:4]) >= min_year:
                        titles.add(title)
                except ValueError:
                    titles.add(title)
            else:
                titles.add(title)
        else:
            titles.add(title)
    return titles

def prompt_actor_id(prompt_text):
    while True:
        s = input(prompt_text).strip()
        if s.isdigit():
            return int(s)
        print("Please enter a numeric TMDB person id (e.g., 4724).")

def main():
    if not API_KEY:
        print("TMDB_KEY environment variable not set. Please set it and rerun.")
        sys.exit(1)

    explain_how_to_find_id()

    a_id = prompt_actor_id("Enter first actor id: ")
    b_id = prompt_actor_id("Enter second actor id: ")

    # Optional: set a minimum release year if you want to focus on newer films
    MIN_YEAR = None   # e.g., 1970 or 1990; None = no filter

    a_movies = fetch_actor_movies(a_id, MIN_YEAR)
    b_movies = fetch_actor_movies(b_id, MIN_YEAR)

    # --- set-only comparison ---
    shared = a_movies & b_movies  # intersection

    print("\nShared movies:")
    if shared:
        for title in sorted(shared):
            print(f"- {title}")
    else:
        print("No current films in common")

if __name__ == "__main__":
    main()
