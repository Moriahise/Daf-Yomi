# Korban HaEdah on Yerushalmi Shekalim

The eight chapter files contain 1,379 English translations made with ChatGPT from
the local Hebrew text (Piotrków, 1898–1900). Each ID combines a Yerushalmi
section reference with the one-based index of the comment in that section.
The source license applies to the Hebrew. No separate English license or
independent human review is recorded. The publication request in approval.json
covers these eight chapters only. Penei Moshe has independent files and credits.

Run from the repository root with Python 3.

```sh
python3 reader/lehrhaus/korban_haedah.py status
python3 reader/lehrhaus/korban_haedah.py check
python3 reader/lehrhaus/korban_haedah.py prefill shekalim 1
python3 reader/lehrhaus/korban_haedah.py bundle shekalim --out shekalim-parts.zip --complete
python3 reader/lehrhaus/korban_haedah.py export _site
```

The build adds matching English to the existing Hebrew sections. The two
public downloads are under `downloads/korban-haedah/`. A changed Hebrew
fingerprint suppresses the corresponding English. For corrections, add
`shekalim.en.json` in this directory with a `comments` object keyed by ID.
An entry with an `en` string overrides the translation. An entry with
`"status": "revoked"` withdraws it. Leave the chapter files intact.
