# Hướng dẫn Deploy, Submit & Xuất file `23120315.pdf`

Tất cả smart contract và test cho **Challenge #0 – #5** đã được triển khai trong các thư mục tương ứng.

> **Lưu ý quan trọng:** Hãy sửa lỗi chính tả email trong Git nếu cần:
> ```powershell
> git config --global user.email "23120315@student.hcmus.edu.vn"
> ```

---

## 1. Tạo ví Deployer & Nạp Sepolia ETH

Trong challenge đầu tiên (hoặc copy cùng `.env` cho các challenge sau để dùng chung 1 ví deployer):

```powershell
cd c:\Blockchain\LAB_03\00-challenge-tokenization
yarn generate          # tạo deployer key được mã hoá trong packages/hardhat/.env
yarn account           # xem địa chỉ deployer và số dư
```

Nạp ETH testnet Sepolia từ faucet (Google Cloud Sepolia Faucet, Alchemy Faucet, hoặc Infura Faucet).

---

## 2. Deploy & Verify lên Sepolia + Deploy Vercel (lặp lại cho từng challenge)

Với mỗi thư mục từ `00-challenge-tokenization` đến `05-challenge-oracles`:

1. **Deploy contract lên Sepolia:**
   ```powershell
   yarn deploy --network sepolia
   ```
   *(Riêng Challenge 3 `RiggedRoll` và Challenge 2 `Vendor`, trước khi deploy lên testnet hãy điền `FRONTEND_ADDRESS` của ví bạn nếu muốn ví đó làm owner, hoặc để trống thì deployer làm owner.)*
   *(Riêng Challenge 4 `DEX`, bỏ comment phần init ở `packages/hardhat/deploy/00_deploy_dex.ts` nếu muốn init pool ngay khi deploy.)*

2. **Verify source code trên Etherscan:**
   ```powershell
   yarn verify --network sepolia
   ```

3. **Chỉnh frontend sang mạng Sepolia:**
   Mở `packages/nextjs/scaffold.config.ts` và đổi:
   ```ts
   targetNetworks: [chains.sepolia],
   ```

4. **Deploy frontend lên Vercel:**
   ```powershell
   yarn vercel:login    # chỉ cần chạy 1 lần
   yarn vercel --prod
   ```

5. **Nộp bài trên SpeedRunEthereum:**
   Mở trang từng challenge tại https://speedrunethereum.com/, kết nối ví và nộp **Vercel URL / Contract Address**:
   - #0: https://speedrunethereum.com/challenge/tokenization
   - #1: https://speedrunethereum.com/challenge/crowdfunding
   - #2: https://speedrunethereum.com/challenge/token-vendor
   - #3: https://speedrunethereum.com/challenge/dice-game
   - #4: https://speedrunethereum.com/challenge/dex
   - #5: https://speedrunethereum.com/challenge/oracles

6. **Chụp screenshot minh chứng submission** và lưu vào `c:\Blockchain\LAB_03\screenshots\`:
   - `challenge_0_tokenization.png`
   - `challenge_1_crowdfunding.png`
   - `challenge_2_token_vendor.png`
   - `challenge_3_dice_game.png`
   - `challenge_4_dex.png`
   - `challenge_5_oracles.png`
   - *(Tuỳ chọn)* `profile_overview.png`

---

## 3. Đẩy code lên GitHub cá nhân

Tạo repo mới trên GitHub (ví dụ `speedrunethereum-23120315`), sau đó chạy:

```powershell
cd c:\Blockchain\LAB_03
git remote add origin https://github.com/<USERNAME>/<REPO_NAME>.git
git branch -M main
git push -u origin main
```

---

## 4. Xuất file `23120315.pdf`

Sau khi đã lưu screenshot vào `screenshots/` và cập nhật link repo/URL trong `scripts/submission_data.json`:

```powershell
python scripts/generate_pdf.py
```

File kết quả sẽ nằm tại `c:\Blockchain\LAB_03\23120315.pdf`.
