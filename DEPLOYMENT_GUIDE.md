## 1. Tạo ví deployer và lấy Sepolia ETH

Chạy trong `00-challenge-tokenization` (các bài sau dùng lại cùng `.env` cũng được):
```powershell
yarn generate
yarn account
```
Sau đó lấy ít Sepolia ETH từ faucet (Alchemy, Infura hoặc Google Cloud Sepolia Faucet).

## 2. Deploy từng challenge (0 -> 5)

Trong mỗi thư mục `00-challenge-tokenization` đến `05-challenge-oracles`:

1. Deploy contract:
   ```powershell
   yarn deploy --network sepolia
   ```
   - Bài 2 (`Vendor`) và bài 3 (`RiggedRoll`): muốn ví frontend làm owner thì điền địa chỉ ví vào script deploy trước khi chạy; để trống thì deployer làm owner.
   - Bài 4 (`DEX`): nếu muốn init pool luôn lúc deploy thì bỏ comment đoạn `init` trong `packages/hardhat/deploy/00_deploy_dex.ts`.

2. Verify trên Etherscan:
   ```powershell
   yarn verify --network sepolia
   ```

3. Mở `packages/nextjs/scaffold.config.ts`, đổi `targetNetworks` sang `[chains.sepolia]`.

4. Deploy frontend lên Vercel:
   ```powershell
   yarn vercel:login
   yarn vercel --prod
   ```

5. Vào SpeedRunEthereum, connect ví rồi nộp:
   - 0: https://speedrunethereum.com/challenge/tokenization
   - 1: https://speedrunethereum.com/challenge/crowdfunding
   - 2: https://speedrunethereum.com/challenge/token-vendor
   - 3: https://speedrunethereum.com/challenge/dice-game
   - 4: https://speedrunethereum.com/challenge/dex
   - 5: https://speedrunethereum.com/challenge/oracles

6. Chụp màn hình xác nhận submit, lưu vào thư mục `screenshots/`:
   - `challenge_0_tokenization.png`
   - `challenge_1_crowdfunding.png`
   - `challenge_2_token_vendor.png`
   - `challenge_3_dice_game.png`
   - `challenge_4_dex.png`
   - `challenge_5_oracles.png`
   - (nếu có) `profile_overview.png`

## 3. Xuất lại PDF

Điền contract address, link Vercel và địa chỉ ví vào `scripts/submission_data.json`, rồi chạy:
```powershell
python scripts/generate_pdf.py
```
File xuất ra là `23120315.pdf`.
