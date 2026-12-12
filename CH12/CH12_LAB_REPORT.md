# Chapter 12 — K-Nearest Neighbors

[Program](main.py) · [Portfolio](../README.md)

## Test Results

When I put weight and quality on the same scale, the prediction changed from `standard` to `premium`. For Sam, the program used the same three people to predict `likes` and a rating of about 4.67 stars.

| Test | Result |
| --- | --- |
| Fruit classification | Orange |
| Animal classification with k = 1 | Dog |
| Animal classification with k = 3 | Cat |
| Animal classification with k = 15 | Dog |
| Before normalization | Standard |
| After normalization | Premium |
| Recommendation for Sam | Likes the movie, about 4.67 out of 5 stars |

### Program output

```text
[{'features': [6, 4], 'label': 'orange'}, {'features': [7, 3], 'label': 'orange'}, {'features': [6, 3], 'label': 'orange'}]
orange
dog
cat
dog
standard
premium
likes
4.666666666666667
4.666666666666667
```

## Reflection Questions

1. **Explain k-nearest neighbors to someone who has never programmed.**

   KNN makes a guess by looking at the most similar examples it already knows. If most of the fruits that look similar to a new fruit are oranges, it guesses that the new fruit is an orange. The k tells it how many nearby examples to check. To predict a number, such as a movie rating, it averages the numbers from those examples.

2. **Two classmates pick k = 1 and k = 15 on the same data and get different answers. What is each one doing wrong, or right?**

   Different k values can give different answers because they use different numbers of neighbors. With k = 1, only the closest example decides, so one bad label can cause a wrong answer. With k = 15, more examples vote, which can reduce the effect of one bad point but also include distant points. In this lab, both choices predict dog: k = 1 picks the mislabeled dog, and k = 15 counts 8 dogs against 7 cats. Using k = 3 predicts cat.

3. **Chapter 12 says Netflix-style recommendations work this way. Describe how someone's viewing history becomes the "features."**

   The viewing history becomes numbers, such as ratings for the same movies. In this lab, [5, 2, 1] means someone rated three shared movies 5, 2, and 1 stars. KNN compares those ratings to find people with similar tastes. It then uses their ratings for a movie the person has not watched to predict whether the person would like it and what rating they might give it.
