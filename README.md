# ALPHA SNIPER AI — Open Source Offline Scanner

An early-stage, dependency-free Python research prototype for exploring market data and screening completed candle bars. The public edition deliberately contains only an offline scanner and synthetic demonstration data. It does not connect to market feeds, accounts or brokers, and it does not place orders.

## Quick start

Requires Python 3. Run from this directory:

```sh
python3 sniper.py sample.csv
```

The included synthetic `DEMO` dataset illustrates a candidate result; it is not live or historical market data. Run `python3 -m unittest discover` for the regression tests.

## Input format

CSV columns: `symbol,timestamp,close,high,low,volume`. Use completed, unique bars of equal duration, with UTC ISO timestamps. The prototype compares the latest bar with the preceding 20 bars and prints a simple watchlist. Its volume ratio is not a time-of-day-adjusted RVOL metric.

## Scope and limitations

- Educational and research use only; not financial advice or a validated strategy.
- No live data, API keys, personal account data, execution, or performance claims.
- No slippage, fees, trading halts, survivorship-bias controls, or position sizing in this scanner.
- Roadmap: data validation, configurable screening, reproducible backtests, documentation and test coverage; paper-trading experiments only after validation.

## 한국어 안내

개인 개발자가 금융시장 데이터 기술을 연구하기 위한 초기 오픈소스 프로젝트입니다. 공개판은 가상 데이터 기반 오프라인 스캐너이며 실시간 거래, 주문, 계좌 연결 기능은 없습니다. 유효한 봉 데이터와 거래량 비교를 통해 관찰 대상 후보를 출력하는 예제입니다. 수익성을 검증하지 않았으며 실제 투자에 직접 사용하지 마세요.

## Contributing

Issues and pull requests with reproducible synthetic fixtures, tests, documentation and data validation improvements are welcome. Do not submit secrets or private account information.
