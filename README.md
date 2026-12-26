# Lab 03 - SpeedRunEthereum

- Họ tên: Nguyễn Đăng Pha
- MSSV: 23120315
- Repo: https://github.com/PhaPDA13/speedrunethereum-lab03
- Ví nộp bài (SpeedRunEthereum): `0x24fD...860A`
- Ví deploy Sepolia: `0x89f6194E5c9CC42beD0CC68A6b85332C686A5A1E`

Bài làm phần cá nhân gồm 6 challenge đầu tiên (0 đến 5) trên [SpeedRunEthereum](https://speedrunethereum.com/), làm bằng Scaffold-ETH 2 + Hardhat. Cả 6 bài đều đã được **ACCEPTED** (`60 / 140 XP`).

## Kết quả

| # | Challenge | Thư mục | Test local | Kết quả SRE | Contract (Sepolia, verified) | Web (Vercel) |
|---|---|---|---|---|---|---|
| 0 | Tokenization | `00-challenge-tokenization` | 3/3 pass | ACCEPTED | `0x769973627245c57f676634446399a69b2c9eb51f` | https://sre-lab03-00-tokenization.vercel.app |
| 1 | Crowdfunding | `01-challenge-crowdfunding` | 13/13 pass | ACCEPTED | `0x70383a907c6e274562d31e87baa8f8e8b425fc92` | https://sre-lab03-01-crowdfunding.vercel.app |
| 2 | Token Vendor | `02-challenge-token-vendor` | 13/13 pass | ACCEPTED | `0x38e60b39b52aff3557515f43b8491df236c9861b` | https://sre-lab03-02-token-vendor.vercel.app |
| 3 | Dice Game | `03-challenge-dice-game` | 8/8 pass | ACCEPTED | `0xabe6f6d5e20cd09c07fb15b4a033217399c51522` | https://sre-lab03-03-dice-game.vercel.app |
| 4 | Build a DEX | `04-challenge-dex` | 12/12 pass | ACCEPTED | `0x09e3e149211cedc162ce73991fa885c69bd7b339` | https://sre-lab03-04-dex.vercel.app |
| 5 | Oracles | `05-challenge-oracles` | 81/81 pass | ACCEPTED | `0xa96784ec91ff4ed34e1d5500fde43079f979f982` | https://sre-lab03-05-oracles.vercel.app |

Các contract phụ (đã verify trên Sepolia):
- Bài 1 `FundingRecipient`: `0xf4a6d50c8fd131868e05755420bf8e79c27d63b1`
- Bài 2 `YourToken`: `0x4a9f2ef20adf9446ddbdbc4fcaf4ff5de60dff9a`
- Bài 3 `DiceGame`: `0x12634ba9fbb5c6fdd8e48ee274106e954cfccbd1`
- Bài 4 `Balloons`: `0xe2734ea4dcfcf3ddcbc4ba15fc2919c075dda4a8`
- Bài 5 `WhitelistOracle`: `0xe16258cde18ddfe580af94c063ca9b88e8b38f4a`
- Bài 5 `ORA`: `0x9016d8b2773e9a94bf818188a9afddaee8d2a31d`
- Bài 5 `StakingOracle`: `0xd872ca9c399c5cae8a4e3d13536e49e8741933a2`
- Bài 5 `Decider`: `0xa611f49c368c3c4cdfaa57c90331f731912092f3`

## Chạy test local

Vào thư mục từng challenge rồi chạy:

```bash
yarn test
```

Báo cáo nộp bài gồm link repo và toàn bộ ảnh minh chứng nằm trong [`23120315.pdf`](./23120315.pdf).
