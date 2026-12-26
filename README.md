# Lab 03 - SpeedRunEthereum

- Họ tên: Nguyễn Đăng Pha
- MSSV: 23120315
- Repo: https://github.com/PhaPDA13/speedrunethereum-lab03

Bài làm phần cá nhân gồm 6 challenge đầu tiên (0 đến 5) trên [SpeedRunEthereum](https://speedrunethereum.com/), làm bằng Scaffold-ETH 2 + Hardhat.

## Các challenge đã làm

| # | Challenge | Thư mục | Contract chính | Test local |
|---|---|---|---|---|
| 0 | Tokenization | `00-challenge-tokenization` | `YourCollectible.sol` | 3/3 pass |
| 1 | Crowdfunding | `01-challenge-crowdfunding` | `CrowdFund.sol`, `FundingRecipient.sol` | 13/13 pass |
| 2 | Token Vendor | `02-challenge-token-vendor` | `YourToken.sol`, `Vendor.sol` | 13/13 pass |
| 3 | Dice Game | `03-challenge-dice-game` | `DiceGame.sol`, `RiggedRoll.sol` | 8/8 pass |
| 4 | Build a DEX | `04-challenge-dex` | `Balloons.sol`, `DEX.sol` | 12/12 pass |
| 5 | Oracles | `05-challenge-oracles` | `WhitelistOracle.sol`, `StakingOracle.sol`, `OptimisticOracle.sol` | 81/81 pass |

## Chạy test

Vào thư mục từng challenge rồi chạy:

```bash
yarn test
```

## Link deploy (Sepolia & Vercel)

| # | Challenge | Contract (Sepolia, verified) | Web (Vercel) |
|---|---|---|---|
| 0 | Tokenization | `0x769973627245c57f676634446399a69b2c9eb51f` | https://sre-lab03-00-tokenization.vercel.app |
| 1 | Crowdfunding | `0x70383a907c6e274562d31e87baa8f8e8b425fc92` | https://sre-lab03-01-crowdfunding.vercel.app |
| 2 | Token Vendor | `0x38e60b39b52aff3557515f43b8491df236c9861b` | https://sre-lab03-02-token-vendor.vercel.app |
| 3 | Dice Game | `0xabe6f6d5e20cd09c07fb15b4a033217399c51522` | https://sre-lab03-03-dice-game.vercel.app |
| 4 | Build a DEX | `0x09e3e149211cedc162ce73991fa885c69bd7b339` | https://sre-lab03-04-dex.vercel.app |
| 5 | Oracles | `0xa96784ec91ff4ed34e1d5500fde43079f979f982` | https://sre-lab03-05-oracles.vercel.app |

Các contract phụ (cũng đã verify trên Sepolia):
- Bài 1 `FundingRecipient`: `0xf4a6d50c8fd131868e05755420bf8e79c27d63b1`
- Bài 2 `YourToken`: `0x4a9f2ef20adf9446ddbdbc4fcaf4ff5de60dff9a`
- Bài 3 `DiceGame`: `0x12634ba9fbb5c6fdd8e48ee274106e954cfccbd1`
- Bài 4 `Balloons`: `0xe2734ea4dcfcf3ddcbc4ba15fc2919c075dda4a8`
- Bài 5 `WhitelistOracle`: `0xe16258cde18ddfe580af94c063ca9b88e8b38f4a`
- Bài 5 `ORA`: `0x9016d8b2773e9a94bf818188a9afddaee8d2a31d`
- Bài 5 `StakingOracle`: `0xd872ca9c399c5cae8a4e3d13536e49e8741933a2`
- Bài 5 `Decider`: `0xa611f49c368c3c4cdfaa57c90331f731912092f3`

Các bước deploy và nộp bài ghi ngắn gọn trong [DEPLOYMENT_GUIDE.md](./DEPLOYMENT_GUIDE.md).
