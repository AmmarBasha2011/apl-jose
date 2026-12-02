# مكتبة jose للغة APL

رموز JOSE وJWT. كلمات عربية للغة APL تلف حزمة Python الحقيقية `jose`.

## التثبيت

```
عمار مكتبة تحميل jose
```

أو من داخل مشروعك:

```apl
استورد jose
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `jose`، فلازم تكون متسطبة:

```
pip install python-jose
```

## الكلمات اللي بتضيفها

**150 عنصراً عربياً** (الدوال: 104، الثوابت: 46).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `جوسيه_باكيندس_أساس_DIR_مفتاح` | `jose.backends.base.DIRKey` | دالة |
| `جوسيه_باكيندس_أساس_DIR_مفتاح_إلى_قاموس` | `jose.backends.base.DIRKey.to_dict` | دالة |
| `جوسيه_باكيندس_أساس_مفتاح` | `jose.backends.base.Key` | دالة |
| `جوسيه_باكيندس_أساس_مفتاح_إلى_بيم` | `jose.backends.base.Key.to_pem` | دالة |
| `جوسيه_باكيندس_أساس_مفتاح_إلى_قاموس` | `jose.backends.base.Key.to_dict` | دالة |
| `جوسيه_باكيندس_أساس_مفتاح_بوبليك_مفتاح` | `jose.backends.base.Key.public_key` | دالة |
| `جوسيه_باكيندس_أساس_مفتاح_ديكريبت` | `jose.backends.base.Key.decrypt` | دالة |
| `جوسيه_باكيندس_أساس_مفتاح_سيجن` | `jose.backends.base.Key.sign` | دالة |
| `جوسيه_باكيندس_أساس_مفتاح_فيريفي` | `jose.backends.base.Key.verify` | دالة |
| `جوسيه_باكيندس_أساس_مفتاح_وراب_مفتاح` | `jose.backends.base.Key.wrap_key` | دالة |
| `جوسيه_باكيندس_أساس_مفتاح_ونوراب_مفتاح` | `jose.backends.base.Key.unwrap_key` | دالة |
| `جوسيه_باكيندس_أساس_مفتاح_ينكريبت` | `jose.backends.base.Key.encrypt` | دالة |
| `جوسيه_باكيندس_رسا_باكيند_RSA_مفتاح` | `jose.backends.rsa_backend.RSAKey` | دالة |
| `جوسيه_باكيندس_رسا_باكيند_RSA_مفتاح_إلى_بيم` | `jose.backends.rsa_backend.RSAKey.to_pem` | دالة |
| `جوسيه_باكيندس_رسا_باكيند_RSA_مفتاح_إلى_قاموس` | `jose.backends.rsa_backend.RSAKey.to_dict` | دالة |
| `جوسيه_باكيندس_رسا_باكيند_RSA_مفتاح_بوبليك_مفتاح` | `jose.backends.rsa_backend.RSAKey.public_key` | دالة |
| `جوسيه_باكيندس_رسا_باكيند_RSA_مفتاح_سيجن` | `jose.backends.rsa_backend.RSAKey.sign` | دالة |
| `جوسيه_باكيندس_رسا_باكيند_RSA_مفتاح_فيريفي` | `jose.backends.rsa_backend.RSAKey.verify` | دالة |
| `جوسيه_باكيندس_رسا_باكيند_RSA_مفتاح_وراب_مفتاح` | `jose.backends.rsa_backend.RSAKey.wrap_key` | دالة |
| `جوسيه_باكيندس_رسا_باكيند_RSA_مفتاح_ونوراب_مفتاح` | `jose.backends.rsa_backend.RSAKey.unwrap_key` | دالة |
| `جوسيه_باكيندس_رسا_باكيند_RSA_مفتاح_يس_بوبليك` | `jose.backends.rsa_backend.RSAKey.is_public` | دالة |
| `جوسيه_باكيندس_رسا_باكيند_بيم_إلى_سبكي` | `jose.backends.rsa_backend.pem_to_spki` | دالة |
| `جوسيه_باكيندس_كريبتوجرافي_باكيند_كريبتوجرافي_AES_مفتاح` | `jose.backends.cryptography_backend.CryptographyAESKey` | دالة |
| `جوسيه_باكيندس_كريبتوجرافي_باكيند_كريبتوجرافي_AES_مفتاح_إلى_قاموس` | `jose.backends.cryptography_backend.CryptographyAESKey.to_dict` | دالة |
| `جوسيه_باكيندس_كريبتوجرافي_باكيند_كريبتوجرافي_AES_مفتاح_ديكريبت` | `jose.backends.cryptography_backend.CryptographyAESKey.decrypt` | دالة |
| `جوسيه_باكيندس_كريبتوجرافي_باكيند_كريبتوجرافي_AES_مفتاح_وراب_مفتاح` | `jose.backends.cryptography_backend.CryptographyAESKey.wrap_key` | دالة |
| `جوسيه_باكيندس_كريبتوجرافي_باكيند_كريبتوجرافي_AES_مفتاح_ونوراب_مفتاح` | `jose.backends.cryptography_backend.CryptographyAESKey.unwrap_key` | دالة |
| `جوسيه_باكيندس_كريبتوجرافي_باكيند_كريبتوجرافي_AES_مفتاح_ينكريبت` | `jose.backends.cryptography_backend.CryptographyAESKey.encrypt` | دالة |
| `جوسيه_باكيندس_كريبتوجرافي_باكيند_كريبتوجرافي_EC_مفتاح` | `jose.backends.cryptography_backend.CryptographyECKey` | دالة |
| `جوسيه_باكيندس_كريبتوجرافي_باكيند_كريبتوجرافي_EC_مفتاح_إلى_بيم` | `jose.backends.cryptography_backend.CryptographyECKey.to_pem` | دالة |
| `جوسيه_باكيندس_كريبتوجرافي_باكيند_كريبتوجرافي_EC_مفتاح_إلى_قاموس` | `jose.backends.cryptography_backend.CryptographyECKey.to_dict` | دالة |
| `جوسيه_باكيندس_كريبتوجرافي_باكيند_كريبتوجرافي_EC_مفتاح_بوبليك_مفتاح` | `jose.backends.cryptography_backend.CryptographyECKey.public_key` | دالة |
| `جوسيه_باكيندس_كريبتوجرافي_باكيند_كريبتوجرافي_EC_مفتاح_سيجن` | `jose.backends.cryptography_backend.CryptographyECKey.sign` | دالة |
| `جوسيه_باكيندس_كريبتوجرافي_باكيند_كريبتوجرافي_EC_مفتاح_فيريفي` | `jose.backends.cryptography_backend.CryptographyECKey.verify` | دالة |
| `جوسيه_باكيندس_كريبتوجرافي_باكيند_كريبتوجرافي_EC_مفتاح_يس_بوبليك` | `jose.backends.cryptography_backend.CryptographyECKey.is_public` | دالة |
| `جوسيه_باكيندس_كريبتوجرافي_باكيند_كريبتوجرافي_HMAC_مفتاح` | `jose.backends.cryptography_backend.CryptographyHMACKey` | دالة |
| `جوسيه_باكيندس_كريبتوجرافي_باكيند_كريبتوجرافي_HMAC_مفتاح_إلى_قاموس` | `jose.backends.cryptography_backend.CryptographyHMACKey.to_dict` | دالة |
| `جوسيه_باكيندس_كريبتوجرافي_باكيند_كريبتوجرافي_HMAC_مفتاح_سيجن` | `jose.backends.cryptography_backend.CryptographyHMACKey.sign` | دالة |
| `جوسيه_باكيندس_كريبتوجرافي_باكيند_كريبتوجرافي_HMAC_مفتاح_فيريفي` | `jose.backends.cryptography_backend.CryptographyHMACKey.verify` | دالة |
| `جوسيه_باكيندس_كريبتوجرافي_باكيند_كريبتوجرافي_RSA_مفتاح` | `jose.backends.cryptography_backend.CryptographyRSAKey` | دالة |
| `جوسيه_باكيندس_كريبتوجرافي_باكيند_كريبتوجرافي_RSA_مفتاح_إلى_بيم` | `jose.backends.cryptography_backend.CryptographyRSAKey.to_pem` | دالة |
| `جوسيه_باكيندس_كريبتوجرافي_باكيند_كريبتوجرافي_RSA_مفتاح_إلى_قاموس` | `jose.backends.cryptography_backend.CryptographyRSAKey.to_dict` | دالة |
| `جوسيه_باكيندس_كريبتوجرافي_باكيند_كريبتوجرافي_RSA_مفتاح_بوبليك_مفتاح` | `jose.backends.cryptography_backend.CryptographyRSAKey.public_key` | دالة |
| `جوسيه_باكيندس_كريبتوجرافي_باكيند_كريبتوجرافي_RSA_مفتاح_سيجن` | `jose.backends.cryptography_backend.CryptographyRSAKey.sign` | دالة |
| `جوسيه_باكيندس_كريبتوجرافي_باكيند_كريبتوجرافي_RSA_مفتاح_فيريفي` | `jose.backends.cryptography_backend.CryptographyRSAKey.verify` | دالة |
| `جوسيه_باكيندس_كريبتوجرافي_باكيند_كريبتوجرافي_RSA_مفتاح_وراب_مفتاح` | `jose.backends.cryptography_backend.CryptographyRSAKey.wrap_key` | دالة |
| `جوسيه_باكيندس_كريبتوجرافي_باكيند_كريبتوجرافي_RSA_مفتاح_ونوراب_مفتاح` | `jose.backends.cryptography_backend.CryptographyRSAKey.unwrap_key` | دالة |
| `جوسيه_باكيندس_كريبتوجرافي_باكيند_كريبتوجرافي_RSA_مفتاح_يس_بوبليك` | `jose.backends.cryptography_backend.CryptographyRSAKey.is_public` | دالة |
| `جوسيه_باكيندس_ناتيف_HMAC_مفتاح` | `jose.backends.native.HMACKey` | دالة |
| `جوسيه_باكيندس_ناتيف_HMAC_مفتاح_إلى_قاموس` | `jose.backends.native.HMACKey.to_dict` | دالة |
| `جوسيه_باكيندس_ناتيف_HMAC_مفتاح_سيجن` | `jose.backends.native.HMACKey.sign` | دالة |
| `جوسيه_باكيندس_ناتيف_HMAC_مفتاح_فيريفي` | `jose.backends.native.HMACKey.verify` | دالة |
| `جوسيه_باكيندس_ناتيف_جلب_عشوائي_بايتات` | `jose.backends.native.get_random_bytes` | دالة |
| `جوسيه_باكيندس_يكدسا_باكيند_يكدسايك_مفتاح` | `jose.backends.ecdsa_backend.ECDSAECKey` | دالة |
| `جوسيه_باكيندس_يكدسا_باكيند_يكدسايك_مفتاح_إلى_بيم` | `jose.backends.ecdsa_backend.ECDSAECKey.to_pem` | دالة |
| `جوسيه_باكيندس_يكدسا_باكيند_يكدسايك_مفتاح_إلى_قاموس` | `jose.backends.ecdsa_backend.ECDSAECKey.to_dict` | دالة |
| `جوسيه_باكيندس_يكدسا_باكيند_يكدسايك_مفتاح_بوبليك_مفتاح` | `jose.backends.ecdsa_backend.ECDSAECKey.public_key` | دالة |
| `جوسيه_باكيندس_يكدسا_باكيند_يكدسايك_مفتاح_سيجن` | `jose.backends.ecdsa_backend.ECDSAECKey.sign` | دالة |
| `جوسيه_باكيندس_يكدسا_باكيند_يكدسايك_مفتاح_شا256` | `jose.backends.ecdsa_backend.ECDSAECKey.SHA256` | دالة |
| `جوسيه_باكيندس_يكدسا_باكيند_يكدسايك_مفتاح_شا384` | `jose.backends.ecdsa_backend.ECDSAECKey.SHA384` | دالة |
| `جوسيه_باكيندس_يكدسا_باكيند_يكدسايك_مفتاح_شا512` | `jose.backends.ecdsa_backend.ECDSAECKey.SHA512` | دالة |
| `جوسيه_باكيندس_يكدسا_باكيند_يكدسايك_مفتاح_فيريفي` | `jose.backends.ecdsa_backend.ECDSAECKey.verify` | دالة |
| `جوسيه_باكيندس_يكدسا_باكيند_يكدسايك_مفتاح_يس_بوبليك` | `jose.backends.ecdsa_backend.ECDSAECKey.is_public` | دالة |
| `جوسيه_جو_جلب_ونفيريفيد_هيدير` | `jose.jwe.get_unverified_header` | دالة |
| `جوسيه_جو_ديكريبت` | `jose.jwe.decrypt` | دالة |
| `جوسيه_جو_ينكريبت` | `jose.jwe.encrypt` | دالة |
| `جوسيه_جوت_جلب_ونفيريفيد_كليمس` | `jose.jwt.get_unverified_claims` | دالة |
| `جوسيه_جوت_جلب_ونفيريفيد_هيدير` | `jose.jwt.get_unverified_header` | دالة |
| `جوسيه_جوت_جلب_ونفيريفيد_هيديرس` | `jose.jwt.get_unverified_headers` | دالة |
| `جوسيه_جوت_ديكود` | `jose.jwt.decode` | دالة |
| `جوسيه_جوت_ينكود` | `jose.jwt.encode` | دالة |
| `جوسيه_جوس_جلب_ونفيريفيد_كليمس` | `jose.jws.get_unverified_claims` | دالة |
| `جوسيه_جوس_جلب_ونفيريفيد_هيدير` | `jose.jws.get_unverified_header` | دالة |
| `جوسيه_جوس_جلب_ونفيريفيد_هيديرس` | `jose.jws.get_unverified_headers` | دالة |
| `جوسيه_جوس_سيجن` | `jose.jws.sign` | دالة |
| `جوسيه_جوس_فيريفي` | `jose.jws.verify` | دالة |
| `جوسيه_جوك_جلب_مفتاح` | `jose.jwk.get_key` | دالة |
| `جوسيه_جوك_ريجيستير_مفتاح` | `jose.jwk.register_key` | دالة |
| `جوسيه_جوك_كونستروكت` | `jose.jwk.construct` | دالة |
| `جوسيه_كونستانتس_الجوريثمس` | `jose.constants.Algorithms` | دالة |
| `جوسيه_كونستانتس_زيبس` | `jose.constants.Zips` | دالة |
| `جوسيه_وتيلس_أساس_64_إلى_لونج` | `jose.utils.base64_to_long` | دالة |
| `جوسيه_وتيلس_أساس_64_ورل_ديكود` | `jose.utils.base64url_decode` | دالة |
| `جوسيه_وتيلس_أساس_64_ورل_ينكود` | `jose.utils.base64url_encode` | دالة |
| `جوسيه_وتيلس_صحيح_ار_إلى_لونج` | `jose.utils.int_arr_to_long` | دالة |
| `جوسيه_وتيلس_فرق_زمني_إجمالي_ثوانٍ` | `jose.utils.timedelta_total_seconds` | دالة |
| `جوسيه_وتيلس_كالكولات_عند_هاش` | `jose.utils.calculate_at_hash` | دالة |
| `جوسيه_وتيلس_لونج_إلى_أساس_64` | `jose.utils.long_to_base64` | دالة |
| `جوسيه_وتيلس_لونج_إلى_بايتات` | `jose.utils.long_to_bytes` | دالة |
| `جوسيه_وتيلس_يس_بيم_فورمات` | `jose.utils.is_pem_format` | دالة |
| `جوسيه_وتيلس_يس_سش_مفتاح` | `jose.utils.is_ssh_key` | دالة |
| `جوسيه_وتيلس_ينسور_بيناري` | `jose.utils.ensure_binary` | دالة |
| `جوسيه_يكسيبتيونس_JOSE_خطأ` | `jose.exceptions.JOSEError` | دالة |
| `جوسيه_يكسيبتيونس_JWE_الجوريثم_ونسوبورتيد_خطأ` | `jose.exceptions.JWEAlgorithmUnsupportedError` | دالة |
| `جوسيه_يكسيبتيونس_JWE_بارس_خطأ` | `jose.exceptions.JWEParseError` | دالة |
| `جوسيه_يكسيبتيونس_JWE_خطأ` | `jose.exceptions.JWEError` | دالة |
| `جوسيه_يكسيبتيونس_JWE_ينفاليد_اوث` | `jose.exceptions.JWEInvalidAuth` | دالة |
| `جوسيه_يكسيبتيونس_JWK_خطأ` | `jose.exceptions.JWKError` | دالة |
| `جوسيه_يكسيبتيونس_JWS_الجوريثم_خطأ` | `jose.exceptions.JWSAlgorithmError` | دالة |
| `جوسيه_يكسيبتيونس_JWS_خطأ` | `jose.exceptions.JWSError` | دالة |
| `جوسيه_يكسيبتيونس_JWS_سيجناتور_خطأ` | `jose.exceptions.JWSSignatureError` | دالة |
| `جوسيه_يكسيبتيونس_JWT_خطأ` | `jose.exceptions.JWTError` | دالة |
| `جوسيه_يكسيبتيونس_JWT_كليمس_خطأ` | `jose.exceptions.JWTClaimsError` | دالة |
| `جوسيه_يكسيبتيونس_منتهي_سيجناتور_خطأ` | `jose.exceptions.ExpiredSignatureError` | دالة |
| `جوسيه_باكيندس_رسا_باكيند_ASN1_تسلسل_ID` | `jose.backends.rsa_backend.ASN1_SEQUENCE_ID` | ثابت |
| `جوسيه_باكيندس_رسا_باكيند_RSA_مفتاح_شا256` | `jose.backends.rsa_backend.RSAKey.SHA256` | ثابت |
| `جوسيه_باكيندس_رسا_باكيند_RSA_مفتاح_شا384` | `jose.backends.rsa_backend.RSAKey.SHA384` | ثابت |
| `جوسيه_باكيندس_رسا_باكيند_RSA_مفتاح_شا512` | `jose.backends.rsa_backend.RSAKey.SHA512` | ثابت |
| `جوسيه_باكيندس_رسا_باكيند_RSA_ينكريبتيون_ASN1_OID` | `jose.backends.rsa_backend.RSA_ENCRYPTION_ASN1_OID` | ثابت |
| `جوسيه_باكيندس_رسا_باكيند_ليجاسي_ينفاليد_PKCS8_RSA_هيدير` | `jose.backends.rsa_backend.LEGACY_INVALID_PKCS8_RSA_HEADER` | ثابت |
| `جوسيه_جو_JWE_SIZE_LIMIT` | `jose.jwe.JWE_SIZE_LIMIT` | ثابت |
| `جوسيه_كونستانتس_JWE_SIZE_LIMIT` | `jose.constants.JWE_SIZE_LIMIT` | ثابت |
| `جوسيه_كونستانتس_الجوريثمس_DEF` | `jose.constants.Algorithms.DEF` | ثابت |
| `جوسيه_كونستانتس_الجوريثمس_DIR` | `jose.constants.Algorithms.DIR` | ثابت |
| `جوسيه_كونستانتس_الجوريثمس_ECDH_ES` | `jose.constants.Algorithms.ECDH_ES` | ثابت |
| `جوسيه_كونستانتس_الجوريثمس_ECDH_ES_ا128كو` | `jose.constants.Algorithms.ECDH_ES_A128KW` | ثابت |
| `جوسيه_كونستانتس_الجوريثمس_ECDH_ES_ا192كو` | `jose.constants.Algorithms.ECDH_ES_A192KW` | ثابت |
| `جوسيه_كونستانتس_الجوريثمس_ECDH_ES_ا256كو` | `jose.constants.Algorithms.ECDH_ES_A256KW` | ثابت |
| `جوسيه_كونستانتس_الجوريثمس_ES256` | `jose.constants.Algorithms.ES256` | ثابت |
| `جوسيه_كونستانتس_الجوريثمس_ES384` | `jose.constants.Algorithms.ES384` | ثابت |
| `جوسيه_كونستانتس_الجوريثمس_ES512` | `jose.constants.Algorithms.ES512` | ثابت |
| `جوسيه_كونستانتس_الجوريثمس_HS256` | `jose.constants.Algorithms.HS256` | ثابت |
| `جوسيه_كونستانتس_الجوريثمس_HS384` | `jose.constants.Algorithms.HS384` | ثابت |
| `جوسيه_كونستانتس_الجوريثمس_HS512` | `jose.constants.Algorithms.HS512` | ثابت |
| `جوسيه_كونستانتس_الجوريثمس_NONE` | `jose.constants.Algorithms.NONE` | ثابت |
| `جوسيه_كونستانتس_الجوريثمس_PBES2_HS256_ا128كو` | `jose.constants.Algorithms.PBES2_HS256_A128KW` | ثابت |
| `جوسيه_كونستانتس_الجوريثمس_PBES2_HS384_ا192كو` | `jose.constants.Algorithms.PBES2_HS384_A192KW` | ثابت |
| `جوسيه_كونستانتس_الجوريثمس_PBES2_HS512_ا256كو` | `jose.constants.Algorithms.PBES2_HS512_A256KW` | ثابت |
| `جوسيه_كونستانتس_الجوريثمس_RS256` | `jose.constants.Algorithms.RS256` | ثابت |
| `جوسيه_كونستانتس_الجوريثمس_RS384` | `jose.constants.Algorithms.RS384` | ثابت |
| `جوسيه_كونستانتس_الجوريثمس_RS512` | `jose.constants.Algorithms.RS512` | ثابت |
| `جوسيه_كونستانتس_الجوريثمس_RSA1_5` | `jose.constants.Algorithms.RSA1_5` | ثابت |
| `جوسيه_كونستانتس_الجوريثمس_RSA_OAEP` | `jose.constants.Algorithms.RSA_OAEP` | ثابت |
| `جوسيه_كونستانتس_الجوريثمس_RSA_OAEP_256` | `jose.constants.Algorithms.RSA_OAEP_256` | ثابت |
| `جوسيه_كونستانتس_الجوريثمس_ا128جكم` | `jose.constants.Algorithms.A128GCM` | ثابت |
| `جوسيه_كونستانتس_الجوريثمس_ا128جكمكو` | `jose.constants.Algorithms.A128GCMKW` | ثابت |
| `جوسيه_كونستانتس_الجوريثمس_ا128كبك` | `jose.constants.Algorithms.A128CBC` | ثابت |
| `جوسيه_كونستانتس_الجوريثمس_ا128كبك_HS256` | `jose.constants.Algorithms.A128CBC_HS256` | ثابت |
| `جوسيه_كونستانتس_الجوريثمس_ا128كو` | `jose.constants.Algorithms.A128KW` | ثابت |
| `جوسيه_كونستانتس_الجوريثمس_ا192جكم` | `jose.constants.Algorithms.A192GCM` | ثابت |
| `جوسيه_كونستانتس_الجوريثمس_ا192جكمكو` | `jose.constants.Algorithms.A192GCMKW` | ثابت |
| `جوسيه_كونستانتس_الجوريثمس_ا192كبك` | `jose.constants.Algorithms.A192CBC` | ثابت |
| `جوسيه_كونستانتس_الجوريثمس_ا192كبك_HS384` | `jose.constants.Algorithms.A192CBC_HS384` | ثابت |
| `جوسيه_كونستانتس_الجوريثمس_ا192كو` | `jose.constants.Algorithms.A192KW` | ثابت |
| `جوسيه_كونستانتس_الجوريثمس_ا256جكم` | `jose.constants.Algorithms.A256GCM` | ثابت |
| `جوسيه_كونستانتس_الجوريثمس_ا256جكمكو` | `jose.constants.Algorithms.A256GCMKW` | ثابت |
| `جوسيه_كونستانتس_الجوريثمس_ا256كبك` | `jose.constants.Algorithms.A256CBC` | ثابت |
| `جوسيه_كونستانتس_الجوريثمس_ا256كبك_HS512` | `jose.constants.Algorithms.A256CBC_HS512` | ثابت |
| `جوسيه_كونستانتس_الجوريثمس_ا256كو` | `jose.constants.Algorithms.A256KW` | ثابت |
| `جوسيه_كونستانتس_زيبس_DEF` | `jose.constants.Zips.DEF` | ثابت |
