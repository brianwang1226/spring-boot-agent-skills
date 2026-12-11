---
name: spring-boot-pq-migration-checklist
description: Use when checking a Spring Boot service's post-quantum migration readiness against NSA advisory PP-26-4956 and the NIST 2030/2035 timeline — TLS versions and hybrid key exchange (X25519MLKEM768), certificate and JWT signing keys, JDK and Bouncy Castle versions, and crypto inventory. Six NSA actions as a concrete self-check list.
---

# Spring Boot Post-Quantum Migration Checklist

Self-check list mapped to the six actions in NSA advisory PP-26-4956
(2026-12-02) and the NIST timeline (deprecate classical public-key crypto
after 2030, disallow after 2035). The full version adds a dual-layer
scanner (kexdoctor machine layer + Java layer), a scored report, and
worked fix diffs.


## 行动1：清点密码学使用
- [ ] 列出全部 TLS 端点、证书、密钥库（PKCS12/JKS）、签名密钥
- [ ] 记录每个触点的算法与位数（RSA/EC/DSA、曲线、有效期）
- [ ] 标记有效期跨越 2030 年的经典密钥证书

## 行动2：TLS 1.3 与混合密钥交换
- [ ] `server.ssl.enabled-protocols` 只含 TLSv1.3（或 1.3+1.2 过渡）
- [ ] 协商组包含 X25519MLKEM768（JDK 27 默认；此前用 BCJSSE 或显式 `jdk.tls.namedGroups`）
- [ ] 用 `openssl s_client` 或 kexdoctor tls 实测协商结果，不只看配置

## 行动3/4：证书与签名密钥
- [ ] 叶子证书密钥迁出 P-256（下次续期换 P-384+）；CA 链无 P-256（Chrome 2027-03-15 拦截）
- [ ] RSA 密钥 ≥3072 过渡，目标 ML-DSA 证书链
- [ ] JWT 签名：先升级全部验证方支持 ML-DSA，再切换签名方
- [ ] 代码签名与 Git 签名密钥纳入同一排期

## 行动5：更新软件
- [ ] JDK ≥25 LTS（ML-KEM/ML-DSA 原语，JEP 496/497）；TLS 混合组目标 JDK 27（JEP 527）
- [ ] Bouncy Castle ≥1.81（混合 TLS），≥1.87 默认首选混合组；<1.79 无定稿 ML-KEM/ML-DSA
- [ ] Spring Boot 保持受支持版本线

## 行动6：分诊无法升级的系统
- [ ] 无法升级的系统隔离网络、缩短数据留存、记录例外与复查日期

## 红线自查（立即处理）
- [ ] 无 DES/3DES/RC4/MD5/SHA-1 签名、RSA<2048、DSA、TLS 1.0/1.1
- [ ] 无硬编码纯经典密钥协商处理长效敏感数据（harvest-now-decrypt-later）

诚实标注：没有任何算法被宣布攻破；CNSA 2.0 面向国家安全系统，商业团队以清单与风险排序为主线。
