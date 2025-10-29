#!/usr/bin/env python3
import sys

current_movie = None
rating_sum = 0
rating_count = 0

for line in sys.stdin:
    line = line.strip()
    movie_id, rating = line.split("\t")
    rating = float(rating)
    
    if current_movie == movie_id:
        rating_sum += rating
        rating_count += 1
    else:
        if current_movie is not None:
            print(f"{current_movie}\t{rating_sum / rating_count:.2f}")
        current_movie = movie_id
        rating_sum = rating
        rating_count = 1

# Output the last movie
if current_movie is not None:
    print(f"{current_movie}\t{rating_sum / rating_count:.2f}")
