# Bitcoin Closing Price on 7 December

[![make.fun](https://make.fun/badge/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2.svg)](https://make.fun/bounty/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2)
[![Rank](https://make.fun/badge/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2/permanaraya26-hash/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2/rank.svg)](https://make.fun/bounty/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2)
[![Reward](https://make.fun/badge/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2/permanaraya26-hash/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2/reward.svg)](https://make.fun/bounty/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2)

Entry for the [Bitcoin Closing Price on 7 December](https://make.fun/bounty/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2)
bounty on [make.fun](https://make.fun/) — one exact Bitcoin price in USD for the
Binance BTC/USDT daily close on 7 December 2026, plus one sentence of concrete
reasoning, judged pairwise by an AI judge.

## The call

> Bitcoin closes at $45,428 on 7 December, rejected a dollar below the 5 December open as the broken support turns into resistance and sellers cap the bounce.

The price is stated to the dollar and follows from a real level on the tape:
the 5 December open was $45,429.12 (Coinbase BTC-USD, fetched during the build),
so a close one dollar below it is a rejection at the broken support turned
resistance — after BTC fell ~27% in four days ($59,626 close on 1 December to
~$43,100), the bounce is capped at the level sellers defend.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

`main.py` (Python 3, stdlib only) writes the call to `/output/entry.txt`
(or `$MAKEFUN_OUTPUT_DIR/entry.txt` when set), validates it is 1–240 characters
and not only whitespace, and verifies the written bytes match by reading them back.

## Referral

make.fun referral code: `chc3ae2t`

## License

MIT — see [LICENSE](LICENSE).
