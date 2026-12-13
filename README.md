# harlow

Harlow Analytics cleans customer lists for small shops and then scores which customers are likely to come back. The cleaning is a few lines of pandas and the scoring is a random forest from scikit-learn.

The tests are good, but the check takes more than a minute on every push. Most of that is the runner downloading and installing pandas and scikit-learn from scratch each time, and when two commits land close together both runs finish even though only the last one matters. The team wants the check fast: reuse the installed packages between runs, drop a run that a newer push has made pointless, and skip the check entirely when only a document changed.
