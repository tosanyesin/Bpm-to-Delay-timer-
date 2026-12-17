# delay-calc

BPM in, delay times out. A practice project for Git, Docker and CI/CD.

You need Git, Python 3, Docker and a free GitHub account.
Run each command inside this folder. On Windows, type `python` for `python3`.

## 1. Run it
    python3 delay.py 120
Expect: `1/4: 500.0 ms`, `1/8: 250.0 ms`, `1/16: 125.0 ms`

    python3 -m unittest
Expect: `Ran 3 tests` and `OK`

## 2. Git: first commit
Git is like saving versions of a mix.

    git init -b main
    git add .
    git commit -m "Add delay calculator"
    git log --oneline
Expect: one line ending in your message.

## 3. Git: branch and merge
A branch is "save as" so you can try things without touching the main mix.

    git switch -c add-half-note

In `delay.py`, add `"1/2": 2.0, ` at the start of `NOTES`. Then:

    git commit -am "Add half note"
    git switch main
    git merge add-half-note
    python3 delay.py 120
Expect: a new line, `1/2: 1000.0 ms`

## 4. Docker
An image is a bounced track; a container is one playback of it.

    docker build -t delay-calc .
    docker run --rm delay-calc 90
Expect: the `1/4` line says `666.67 ms`

## 5. CI
Make an empty repo on GitHub (no README), then:

    git remote add origin https://github.com/YOUR-NAME/delay-calc.git
    git push -u origin main
Expect: a green tick under the Actions tab.

## 6. Break it on purpose
    git switch -c break-it
In `delay.py`, change `60000` to `6000`. Then:

    git commit -am "Break the maths"
    git push -u origin break-it
Open a pull request on GitHub.
Expect: a red cross. Fix the number, commit, push, and it turns green.
Merge the pull request, then `git switch main` and `git pull`.

## 7. CD: release it
    git tag v1.0.0
    git push origin v1.0.0
Expect: `test` passes, then `publish` runs and a package appears on your GitHub profile.
