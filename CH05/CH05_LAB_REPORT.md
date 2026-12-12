# Chapter 5 — Hash Tables

[Program](main.py) · [Portfolio](../README.md)

## Test Results

### Page cache

I made five requests, but the program only needed three calls to the simulated server. My first visit to the home page was a miss. The next two were hits because the program had saved a copy.

| Request | Page | Cache result |
| ---: | --- | --- |
| 1 | `/home` | Miss |
| 2 | `/about` | Miss |
| 3 | `/home` | Hit |
| 4 | `/contact` | Miss |
| 5 | `/home` | Hit |

### Hash quality

I tried two ways to place the same 12 names into eight slots. Each time a name went into a slot that already had a name, the program counted one collision.

| Hash function | Collisions | Longest chain |
| --- | ---: | ---: |
| `simple_hash` adds the character codes | 6 | 3 |
| `bad_hash` uses the length of the name | 8 | 4 |

In a separate test, I stored three keys in a table with five slots. Dividing 3 by 5 gave a load factor of 0.6. Looking up a missing key gave me `None`.

### Program output

```text
555-1234
Not found
Allowed to vote
Already voted!
Allowed to vote
MISS:
Contents of http://site.test/home
MISS:
Contents of http://site.test/about
HIT:
Contents of http://site.test/home
MISS:
Contents of http://site.test/contact
HIT:
Contents of http://site.test/home
10
20
None
0.6
6
3
8
4
```

## Reflection Questions

1. **Explain a hash table to someone who has never programmed.**

   I think of a hash table as a row of numbered mailboxes. A rule called a hash function uses a name to tell me which box to open. If two names share a box, I check the names inside.

2. **Chapter 5 says lookups are fast "on average." When is that not true, and what makes it go wrong?**

   A lookup slows down when too many names share a spot. My rule based on name length put Tom, Sam, Ava, and Mia together because each name has three letters. I might have to check all four to find Mia.

3. **Your page cache avoided repeating expensive work. Where have you seen caching in software you use?**

   When I visit a website, my browser can save a copy of its logo. As I move to other pages, it can reuse that copy. My program did the same thing when I asked for the home page two more times.
