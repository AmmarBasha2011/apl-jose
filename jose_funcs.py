"""مولّد تلقائياً — مكتبة jose لـ APL.

رموز JOSE وJWT.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية jose، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

JOSE_FUNCS = {
    "جوسيه_باكيندس_أساس_DIR_مفتاح": "jose.backends.base.DIRKey",
    "جوسيه_باكيندس_أساس_DIR_مفتاح_إلى_قاموس": "jose.backends.base.DIRKey.to_dict",
    "جوسيه_باكيندس_أساس_مفتاح": "jose.backends.base.Key",
    "جوسيه_باكيندس_أساس_مفتاح_إلى_بيم": "jose.backends.base.Key.to_pem",
    "جوسيه_باكيندس_أساس_مفتاح_إلى_قاموس": "jose.backends.base.Key.to_dict",
    "جوسيه_باكيندس_أساس_مفتاح_بوبليك_مفتاح": "jose.backends.base.Key.public_key",
    "جوسيه_باكيندس_أساس_مفتاح_ديكريبت": "jose.backends.base.Key.decrypt",
    "جوسيه_باكيندس_أساس_مفتاح_سيجن": "jose.backends.base.Key.sign",
    "جوسيه_باكيندس_أساس_مفتاح_فيريفي": "jose.backends.base.Key.verify",
    "جوسيه_باكيندس_أساس_مفتاح_وراب_مفتاح": "jose.backends.base.Key.wrap_key",
    "جوسيه_باكيندس_أساس_مفتاح_ونوراب_مفتاح": "jose.backends.base.Key.unwrap_key",
    "جوسيه_باكيندس_أساس_مفتاح_ينكريبت": "jose.backends.base.Key.encrypt",
    "جوسيه_باكيندس_رسا_باكيند_RSA_مفتاح": "jose.backends.rsa_backend.RSAKey",
    "جوسيه_باكيندس_رسا_باكيند_RSA_مفتاح_إلى_بيم": "jose.backends.rsa_backend.RSAKey.to_pem",
    "جوسيه_باكيندس_رسا_باكيند_RSA_مفتاح_إلى_قاموس": "jose.backends.rsa_backend.RSAKey.to_dict",
    "جوسيه_باكيندس_رسا_باكيند_RSA_مفتاح_بوبليك_مفتاح": "jose.backends.rsa_backend.RSAKey.public_key",
    "جوسيه_باكيندس_رسا_باكيند_RSA_مفتاح_سيجن": "jose.backends.rsa_backend.RSAKey.sign",
    "جوسيه_باكيندس_رسا_باكيند_RSA_مفتاح_فيريفي": "jose.backends.rsa_backend.RSAKey.verify",
    "جوسيه_باكيندس_رسا_باكيند_RSA_مفتاح_وراب_مفتاح": "jose.backends.rsa_backend.RSAKey.wrap_key",
    "جوسيه_باكيندس_رسا_باكيند_RSA_مفتاح_ونوراب_مفتاح": "jose.backends.rsa_backend.RSAKey.unwrap_key",
    "جوسيه_باكيندس_رسا_باكيند_RSA_مفتاح_يس_بوبليك": "jose.backends.rsa_backend.RSAKey.is_public",
    "جوسيه_باكيندس_رسا_باكيند_بيم_إلى_سبكي": "jose.backends.rsa_backend.pem_to_spki",
    "جوسيه_باكيندس_كريبتوجرافي_باكيند_كريبتوجرافي_AES_مفتاح": "jose.backends.cryptography_backend.CryptographyAESKey",
    "جوسيه_باكيندس_كريبتوجرافي_باكيند_كريبتوجرافي_AES_مفتاح_إلى_قاموس": "jose.backends.cryptography_backend.CryptographyAESKey.to_dict",
    "جوسيه_باكيندس_كريبتوجرافي_باكيند_كريبتوجرافي_AES_مفتاح_ديكريبت": "jose.backends.cryptography_backend.CryptographyAESKey.decrypt",
    "جوسيه_باكيندس_كريبتوجرافي_باكيند_كريبتوجرافي_AES_مفتاح_وراب_مفتاح": "jose.backends.cryptography_backend.CryptographyAESKey.wrap_key",
    "جوسيه_باكيندس_كريبتوجرافي_باكيند_كريبتوجرافي_AES_مفتاح_ونوراب_مفتاح": "jose.backends.cryptography_backend.CryptographyAESKey.unwrap_key",
    "جوسيه_باكيندس_كريبتوجرافي_باكيند_كريبتوجرافي_AES_مفتاح_ينكريبت": "jose.backends.cryptography_backend.CryptographyAESKey.encrypt",
    "جوسيه_باكيندس_كريبتوجرافي_باكيند_كريبتوجرافي_EC_مفتاح": "jose.backends.cryptography_backend.CryptographyECKey",
    "جوسيه_باكيندس_كريبتوجرافي_باكيند_كريبتوجرافي_EC_مفتاح_إلى_بيم": "jose.backends.cryptography_backend.CryptographyECKey.to_pem",
    "جوسيه_باكيندس_كريبتوجرافي_باكيند_كريبتوجرافي_EC_مفتاح_إلى_قاموس": "jose.backends.cryptography_backend.CryptographyECKey.to_dict",
    "جوسيه_باكيندس_كريبتوجرافي_باكيند_كريبتوجرافي_EC_مفتاح_بوبليك_مفتاح": "jose.backends.cryptography_backend.CryptographyECKey.public_key",
    "جوسيه_باكيندس_كريبتوجرافي_باكيند_كريبتوجرافي_EC_مفتاح_سيجن": "jose.backends.cryptography_backend.CryptographyECKey.sign",
    "جوسيه_باكيندس_كريبتوجرافي_باكيند_كريبتوجرافي_EC_مفتاح_فيريفي": "jose.backends.cryptography_backend.CryptographyECKey.verify",
    "جوسيه_باكيندس_كريبتوجرافي_باكيند_كريبتوجرافي_EC_مفتاح_يس_بوبليك": "jose.backends.cryptography_backend.CryptographyECKey.is_public",
    "جوسيه_باكيندس_كريبتوجرافي_باكيند_كريبتوجرافي_HMAC_مفتاح": "jose.backends.cryptography_backend.CryptographyHMACKey",
    "جوسيه_باكيندس_كريبتوجرافي_باكيند_كريبتوجرافي_HMAC_مفتاح_إلى_قاموس": "jose.backends.cryptography_backend.CryptographyHMACKey.to_dict",
    "جوسيه_باكيندس_كريبتوجرافي_باكيند_كريبتوجرافي_HMAC_مفتاح_سيجن": "jose.backends.cryptography_backend.CryptographyHMACKey.sign",
    "جوسيه_باكيندس_كريبتوجرافي_باكيند_كريبتوجرافي_HMAC_مفتاح_فيريفي": "jose.backends.cryptography_backend.CryptographyHMACKey.verify",
    "جوسيه_باكيندس_كريبتوجرافي_باكيند_كريبتوجرافي_RSA_مفتاح": "jose.backends.cryptography_backend.CryptographyRSAKey",
    "جوسيه_باكيندس_كريبتوجرافي_باكيند_كريبتوجرافي_RSA_مفتاح_إلى_بيم": "jose.backends.cryptography_backend.CryptographyRSAKey.to_pem",
    "جوسيه_باكيندس_كريبتوجرافي_باكيند_كريبتوجرافي_RSA_مفتاح_إلى_قاموس": "jose.backends.cryptography_backend.CryptographyRSAKey.to_dict",
    "جوسيه_باكيندس_كريبتوجرافي_باكيند_كريبتوجرافي_RSA_مفتاح_بوبليك_مفتاح": "jose.backends.cryptography_backend.CryptographyRSAKey.public_key",
    "جوسيه_باكيندس_كريبتوجرافي_باكيند_كريبتوجرافي_RSA_مفتاح_سيجن": "jose.backends.cryptography_backend.CryptographyRSAKey.sign",
    "جوسيه_باكيندس_كريبتوجرافي_باكيند_كريبتوجرافي_RSA_مفتاح_فيريفي": "jose.backends.cryptography_backend.CryptographyRSAKey.verify",
    "جوسيه_باكيندس_كريبتوجرافي_باكيند_كريبتوجرافي_RSA_مفتاح_وراب_مفتاح": "jose.backends.cryptography_backend.CryptographyRSAKey.wrap_key",
    "جوسيه_باكيندس_كريبتوجرافي_باكيند_كريبتوجرافي_RSA_مفتاح_ونوراب_مفتاح": "jose.backends.cryptography_backend.CryptographyRSAKey.unwrap_key",
    "جوسيه_باكيندس_كريبتوجرافي_باكيند_كريبتوجرافي_RSA_مفتاح_يس_بوبليك": "jose.backends.cryptography_backend.CryptographyRSAKey.is_public",
    "جوسيه_باكيندس_ناتيف_HMAC_مفتاح": "jose.backends.native.HMACKey",
    "جوسيه_باكيندس_ناتيف_HMAC_مفتاح_إلى_قاموس": "jose.backends.native.HMACKey.to_dict",
    "جوسيه_باكيندس_ناتيف_HMAC_مفتاح_سيجن": "jose.backends.native.HMACKey.sign",
    "جوسيه_باكيندس_ناتيف_HMAC_مفتاح_فيريفي": "jose.backends.native.HMACKey.verify",
    "جوسيه_باكيندس_ناتيف_جلب_عشوائي_بايتات": "jose.backends.native.get_random_bytes",
    "جوسيه_باكيندس_يكدسا_باكيند_يكدسايك_مفتاح": "jose.backends.ecdsa_backend.ECDSAECKey",
    "جوسيه_باكيندس_يكدسا_باكيند_يكدسايك_مفتاح_إلى_بيم": "jose.backends.ecdsa_backend.ECDSAECKey.to_pem",
    "جوسيه_باكيندس_يكدسا_باكيند_يكدسايك_مفتاح_إلى_قاموس": "jose.backends.ecdsa_backend.ECDSAECKey.to_dict",
    "جوسيه_باكيندس_يكدسا_باكيند_يكدسايك_مفتاح_بوبليك_مفتاح": "jose.backends.ecdsa_backend.ECDSAECKey.public_key",
    "جوسيه_باكيندس_يكدسا_باكيند_يكدسايك_مفتاح_سيجن": "jose.backends.ecdsa_backend.ECDSAECKey.sign",
    "جوسيه_باكيندس_يكدسا_باكيند_يكدسايك_مفتاح_شا256": "jose.backends.ecdsa_backend.ECDSAECKey.SHA256",
    "جوسيه_باكيندس_يكدسا_باكيند_يكدسايك_مفتاح_شا384": "jose.backends.ecdsa_backend.ECDSAECKey.SHA384",
    "جوسيه_باكيندس_يكدسا_باكيند_يكدسايك_مفتاح_شا512": "jose.backends.ecdsa_backend.ECDSAECKey.SHA512",
    "جوسيه_باكيندس_يكدسا_باكيند_يكدسايك_مفتاح_فيريفي": "jose.backends.ecdsa_backend.ECDSAECKey.verify",
    "جوسيه_باكيندس_يكدسا_باكيند_يكدسايك_مفتاح_يس_بوبليك": "jose.backends.ecdsa_backend.ECDSAECKey.is_public",
    "جوسيه_جو_جلب_ونفيريفيد_هيدير": "jose.jwe.get_unverified_header",
    "جوسيه_جو_ديكريبت": "jose.jwe.decrypt",
    "جوسيه_جو_ينكريبت": "jose.jwe.encrypt",
    "جوسيه_جوت_جلب_ونفيريفيد_كليمس": "jose.jwt.get_unverified_claims",
    "جوسيه_جوت_جلب_ونفيريفيد_هيدير": "jose.jwt.get_unverified_header",
    "جوسيه_جوت_جلب_ونفيريفيد_هيديرس": "jose.jwt.get_unverified_headers",
    "جوسيه_جوت_ديكود": "jose.jwt.decode",
    "جوسيه_جوت_ينكود": "jose.jwt.encode",
    "جوسيه_جوس_جلب_ونفيريفيد_كليمس": "jose.jws.get_unverified_claims",
    "جوسيه_جوس_جلب_ونفيريفيد_هيدير": "jose.jws.get_unverified_header",
    "جوسيه_جوس_جلب_ونفيريفيد_هيديرس": "jose.jws.get_unverified_headers",
    "جوسيه_جوس_سيجن": "jose.jws.sign",
    "جوسيه_جوس_فيريفي": "jose.jws.verify",
    "جوسيه_جوك_جلب_مفتاح": "jose.jwk.get_key",
    "جوسيه_جوك_ريجيستير_مفتاح": "jose.jwk.register_key",
    "جوسيه_جوك_كونستروكت": "jose.jwk.construct",
    "جوسيه_كونستانتس_الجوريثمس": "jose.constants.Algorithms",
    "جوسيه_كونستانتس_زيبس": "jose.constants.Zips",
    "جوسيه_وتيلس_أساس_64_إلى_لونج": "jose.utils.base64_to_long",
    "جوسيه_وتيلس_أساس_64_ورل_ديكود": "jose.utils.base64url_decode",
    "جوسيه_وتيلس_أساس_64_ورل_ينكود": "jose.utils.base64url_encode",
    "جوسيه_وتيلس_صحيح_ار_إلى_لونج": "jose.utils.int_arr_to_long",
    "جوسيه_وتيلس_فرق_زمني_إجمالي_ثوانٍ": "jose.utils.timedelta_total_seconds",
    "جوسيه_وتيلس_كالكولات_عند_هاش": "jose.utils.calculate_at_hash",
    "جوسيه_وتيلس_لونج_إلى_أساس_64": "jose.utils.long_to_base64",
    "جوسيه_وتيلس_لونج_إلى_بايتات": "jose.utils.long_to_bytes",
    "جوسيه_وتيلس_يس_بيم_فورمات": "jose.utils.is_pem_format",
    "جوسيه_وتيلس_يس_سش_مفتاح": "jose.utils.is_ssh_key",
    "جوسيه_وتيلس_ينسور_بيناري": "jose.utils.ensure_binary",
    "جوسيه_يكسيبتيونس_JOSE_خطأ": "jose.exceptions.JOSEError",
    "جوسيه_يكسيبتيونس_JWE_الجوريثم_ونسوبورتيد_خطأ": "jose.exceptions.JWEAlgorithmUnsupportedError",
    "جوسيه_يكسيبتيونس_JWE_بارس_خطأ": "jose.exceptions.JWEParseError",
    "جوسيه_يكسيبتيونس_JWE_خطأ": "jose.exceptions.JWEError",
    "جوسيه_يكسيبتيونس_JWE_ينفاليد_اوث": "jose.exceptions.JWEInvalidAuth",
    "جوسيه_يكسيبتيونس_JWK_خطأ": "jose.exceptions.JWKError",
    "جوسيه_يكسيبتيونس_JWS_الجوريثم_خطأ": "jose.exceptions.JWSAlgorithmError",
    "جوسيه_يكسيبتيونس_JWS_خطأ": "jose.exceptions.JWSError",
    "جوسيه_يكسيبتيونس_JWS_سيجناتور_خطأ": "jose.exceptions.JWSSignatureError",
    "جوسيه_يكسيبتيونس_JWT_خطأ": "jose.exceptions.JWTError",
    "جوسيه_يكسيبتيونس_JWT_كليمس_خطأ": "jose.exceptions.JWTClaimsError",
    "جوسيه_يكسيبتيونس_منتهي_سيجناتور_خطأ": "jose.exceptions.ExpiredSignatureError",
}

JOSE_CONSTS = {
    "جوسيه_باكيندس_رسا_باكيند_ASN1_تسلسل_ID": "jose.backends.rsa_backend.ASN1_SEQUENCE_ID",
    "جوسيه_باكيندس_رسا_باكيند_RSA_مفتاح_شا256": "jose.backends.rsa_backend.RSAKey.SHA256",
    "جوسيه_باكيندس_رسا_باكيند_RSA_مفتاح_شا384": "jose.backends.rsa_backend.RSAKey.SHA384",
    "جوسيه_باكيندس_رسا_باكيند_RSA_مفتاح_شا512": "jose.backends.rsa_backend.RSAKey.SHA512",
    "جوسيه_باكيندس_رسا_باكيند_RSA_ينكريبتيون_ASN1_OID": "jose.backends.rsa_backend.RSA_ENCRYPTION_ASN1_OID",
    "جوسيه_باكيندس_رسا_باكيند_ليجاسي_ينفاليد_PKCS8_RSA_هيدير": "jose.backends.rsa_backend.LEGACY_INVALID_PKCS8_RSA_HEADER",
    "جوسيه_جو_JWE_SIZE_LIMIT": "jose.jwe.JWE_SIZE_LIMIT",
    "جوسيه_كونستانتس_JWE_SIZE_LIMIT": "jose.constants.JWE_SIZE_LIMIT",
    "جوسيه_كونستانتس_الجوريثمس_DEF": "jose.constants.Algorithms.DEF",
    "جوسيه_كونستانتس_الجوريثمس_DIR": "jose.constants.Algorithms.DIR",
    "جوسيه_كونستانتس_الجوريثمس_ECDH_ES": "jose.constants.Algorithms.ECDH_ES",
    "جوسيه_كونستانتس_الجوريثمس_ECDH_ES_ا128كو": "jose.constants.Algorithms.ECDH_ES_A128KW",
    "جوسيه_كونستانتس_الجوريثمس_ECDH_ES_ا192كو": "jose.constants.Algorithms.ECDH_ES_A192KW",
    "جوسيه_كونستانتس_الجوريثمس_ECDH_ES_ا256كو": "jose.constants.Algorithms.ECDH_ES_A256KW",
    "جوسيه_كونستانتس_الجوريثمس_ES256": "jose.constants.Algorithms.ES256",
    "جوسيه_كونستانتس_الجوريثمس_ES384": "jose.constants.Algorithms.ES384",
    "جوسيه_كونستانتس_الجوريثمس_ES512": "jose.constants.Algorithms.ES512",
    "جوسيه_كونستانتس_الجوريثمس_HS256": "jose.constants.Algorithms.HS256",
    "جوسيه_كونستانتس_الجوريثمس_HS384": "jose.constants.Algorithms.HS384",
    "جوسيه_كونستانتس_الجوريثمس_HS512": "jose.constants.Algorithms.HS512",
    "جوسيه_كونستانتس_الجوريثمس_NONE": "jose.constants.Algorithms.NONE",
    "جوسيه_كونستانتس_الجوريثمس_PBES2_HS256_ا128كو": "jose.constants.Algorithms.PBES2_HS256_A128KW",
    "جوسيه_كونستانتس_الجوريثمس_PBES2_HS384_ا192كو": "jose.constants.Algorithms.PBES2_HS384_A192KW",
    "جوسيه_كونستانتس_الجوريثمس_PBES2_HS512_ا256كو": "jose.constants.Algorithms.PBES2_HS512_A256KW",
    "جوسيه_كونستانتس_الجوريثمس_RS256": "jose.constants.Algorithms.RS256",
    "جوسيه_كونستانتس_الجوريثمس_RS384": "jose.constants.Algorithms.RS384",
    "جوسيه_كونستانتس_الجوريثمس_RS512": "jose.constants.Algorithms.RS512",
    "جوسيه_كونستانتس_الجوريثمس_RSA1_5": "jose.constants.Algorithms.RSA1_5",
    "جوسيه_كونستانتس_الجوريثمس_RSA_OAEP": "jose.constants.Algorithms.RSA_OAEP",
    "جوسيه_كونستانتس_الجوريثمس_RSA_OAEP_256": "jose.constants.Algorithms.RSA_OAEP_256",
    "جوسيه_كونستانتس_الجوريثمس_ا128جكم": "jose.constants.Algorithms.A128GCM",
    "جوسيه_كونستانتس_الجوريثمس_ا128جكمكو": "jose.constants.Algorithms.A128GCMKW",
    "جوسيه_كونستانتس_الجوريثمس_ا128كبك": "jose.constants.Algorithms.A128CBC",
    "جوسيه_كونستانتس_الجوريثمس_ا128كبك_HS256": "jose.constants.Algorithms.A128CBC_HS256",
    "جوسيه_كونستانتس_الجوريثمس_ا128كو": "jose.constants.Algorithms.A128KW",
    "جوسيه_كونستانتس_الجوريثمس_ا192جكم": "jose.constants.Algorithms.A192GCM",
    "جوسيه_كونستانتس_الجوريثمس_ا192جكمكو": "jose.constants.Algorithms.A192GCMKW",
    "جوسيه_كونستانتس_الجوريثمس_ا192كبك": "jose.constants.Algorithms.A192CBC",
    "جوسيه_كونستانتس_الجوريثمس_ا192كبك_HS384": "jose.constants.Algorithms.A192CBC_HS384",
    "جوسيه_كونستانتس_الجوريثمس_ا192كو": "jose.constants.Algorithms.A192KW",
    "جوسيه_كونستانتس_الجوريثمس_ا256جكم": "jose.constants.Algorithms.A256GCM",
    "جوسيه_كونستانتس_الجوريثمس_ا256جكمكو": "jose.constants.Algorithms.A256GCMKW",
    "جوسيه_كونستانتس_الجوريثمس_ا256كبك": "jose.constants.Algorithms.A256CBC",
    "جوسيه_كونستانتس_الجوريثمس_ا256كبك_HS512": "jose.constants.Algorithms.A256CBC_HS512",
    "جوسيه_كونستانتس_الجوريثمس_ا256كو": "jose.constants.Algorithms.A256KW",
    "جوسيه_كونستانتس_زيبس_DEF": "jose.constants.Zips.DEF",
}

IMPORT_MODULES = ['jose', 'jose.backends.base', 'jose.backends.cryptography_backend', 'jose.backends.ecdsa_backend', 'jose.backends.native', 'jose.backends.rsa_backend', 'jose.constants', 'jose.exceptions', 'jose.jwe', 'jose.jwk', 'jose.jws', 'jose.jwt', 'jose.utils']
IMPORT_CHECK = r"(?<![\w.])(?:jose)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

JOSE_HELP = [
    "# jose - رموز JOSE وJWT",
]

_JOSE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _jose_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in JOSE_CONSTS:
        return JOSE_CONSTS[word]
    if word in JOSE_FUNCS:
        return JOSE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def JOSE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _JOSE_TOKEN.sub(_jose_replace, text)
