# Chapter 3 — Recursion and the File System Explorer

[Program](main.py) · [Portfolio](../README.md)

## Test Results

| Test | Result |
| --- | --- |
| Find `2023.pdf` | `/root/documents/taxes/2023.pdf` |
| Find `does_not_exist.txt` | `None` |
| Count files | 9 |
| Add file sizes | 374 |
| Print the folder tree | Each level adds two spaces of indentation. |

### Following the search for 2023.pdf

The program checked `2022.pdf` and then found `2023.pdf`. The arrows show it going back up one folder at a time. It already had the file path, so it skipped the music folder.

```text
    -> entering: /root/documents/taxes
      -> entering: /root/documents/taxes/2022.pdf
      <- exiting: /root/documents/taxes/2022.pdf
      -> entering: /root/documents/taxes/2023.pdf
      <- exiting: /root/documents/taxes/2023.pdf
    <- exiting: /root/documents/taxes
  <- exiting: /root/documents
<- exiting: /root
/root/documents/taxes/2023.pdf
```

The second file was missing, so the program checked every folder. It went into `empty_folder`, came right back out, and returned `None`.

<details>
<summary>Full program output, including both searches and the folder tree</summary>

```text
----- Task 1: find_file -----
-> entering: /root
  -> entering: /root/readme.txt
  <- exiting: /root/readme.txt
  -> entering: /root/photo.jpg
  <- exiting: /root/photo.jpg
  -> entering: /root/documents
    -> entering: /root/documents/resume.docx
    <- exiting: /root/documents/resume.docx
    -> entering: /root/documents/cover_letter.docx
    <- exiting: /root/documents/cover_letter.docx
    -> entering: /root/documents/taxes
      -> entering: /root/documents/taxes/2022.pdf
      <- exiting: /root/documents/taxes/2022.pdf
      -> entering: /root/documents/taxes/2023.pdf
      <- exiting: /root/documents/taxes/2023.pdf
    <- exiting: /root/documents/taxes
  <- exiting: /root/documents
<- exiting: /root
/root/documents/taxes/2023.pdf
-> entering: /root
  -> entering: /root/readme.txt
  <- exiting: /root/readme.txt
  -> entering: /root/photo.jpg
  <- exiting: /root/photo.jpg
  -> entering: /root/documents
    -> entering: /root/documents/resume.docx
    <- exiting: /root/documents/resume.docx
    -> entering: /root/documents/cover_letter.docx
    <- exiting: /root/documents/cover_letter.docx
    -> entering: /root/documents/taxes
      -> entering: /root/documents/taxes/2022.pdf
      <- exiting: /root/documents/taxes/2022.pdf
      -> entering: /root/documents/taxes/2023.pdf
      <- exiting: /root/documents/taxes/2023.pdf
    <- exiting: /root/documents/taxes
  <- exiting: /root/documents
  -> entering: /root/music
    -> entering: /root/music/song1.mp3
    <- exiting: /root/music/song1.mp3
    -> entering: /root/music/song2.mp3
    <- exiting: /root/music/song2.mp3
    -> entering: /root/music/playlists
      -> entering: /root/music/playlists/workout.m3u
      <- exiting: /root/music/playlists/workout.m3u
    <- exiting: /root/music/playlists
  <- exiting: /root/music
  -> entering: /root/empty_folder
  <- exiting: /root/empty_folder
<- exiting: /root
None
----- Task 2: count_files -----
9
----- Task 3: total_size -----
374
----- Task 4 (bonus): print_tree_with_depth -----
root
  readme.txt
  photo.jpg
  documents
    resume.docx
    cover_letter.docx
    taxes
      2022.pdf
      2023.pdf
  music
    song1.mp3
    song2.mp3
    playlists
      workout.m3u
  empty_folder
```

</details>

## Reflection Questions

1. **Explain recursion to someone who has never programmed.**

   I picture looking for a key in a box that has smaller boxes inside. Each time I open another box, I search it the same way. An empty box is a base case because there’s nothing left inside to check.

2. **An empty folder is a legitimate base case, not an error. Why does treating it as an error break the program?**

   An empty folder just means I can move on to the next one. My search returns `None` for that folder and keeps looking. If the program stopped with an error, it could miss a file in another folder.

3. **A folder nested 10,000 levels deep would crash your code. Why?**

   Python keeps each folder search on hold while it checks the next folder inside it. At 10,000 levels, I’d hit Python’s usual recursion limit and get a `RecursionError`. I could use a loop to work through a list of folders instead.
