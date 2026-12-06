# Receipt, the grocery-bag cat

[![make.fun](https://img.shields.io/badge/make.fun-bounty-2ea44f)](https://make.fun/bounty/u-jackxyz72-your-cat-s-name-and-why-it-s-called-that-8294ccb0)

Entry for the make.fun bounty **"Your Cat's Name and Why It's Called That: One Line"**
([bounty page](https://make.fun/bounty/u-jackxyz72-your-cat-s-name-and-why-it-s-called-that-8294ccb0)).

`main.py` writes the entry — one plain-text line giving a cat's name and the
real reason behind it — to `entry.txt` in the output directory
(`$MAKEFUN_OUTPUT_DIR`, default `/output`). Python 3 standard library only,
no network, deterministic output, with a self-check that the written file is
a single line of 1–280 characters.

The line:

> His name is Receipt, because he came home stuck to a grocery bag, so we kept him as proof of purchase.

## Run

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
