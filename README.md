# OWASP Top 10 Code Fix

Author: Evan Pritchard

Date: November 30, 2026

## Project Overview

This assignment examines ten vulnerable code samples across seven OWASP Top 10:2021 categories. Each correction shows how a programming decision can protect accounts, passwords, or application data. These are small code examples for understanding security problems, not a complete web application.

## Vulnerability Analysis

### 1. Broken Access Control — JavaScript

**Security Risk:** Without access checks, changing a profile ID could reveal another user's account information.

**Code Fix:** Check authentication and compare the requested ID with the signed-in user's ID.

**Explanation:** Only the owner can retrieve the profile. The response includes an ID and username, while missing records and database errors receive basic messages.

[Source](01_broken_access_control.js) | [OWASP Authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html)

### 2. Broken Access Control — Python

**Security Risk:** An unchecked account lookup lets visitors request information that belongs to someone else.

**Code Fix:** Use Flask-Login to confirm authentication and account ownership before querying.

**Explanation:** Requests without permission are rejected before accessing the database. The code handles missing accounts and returns only the ID and username instead of the entire account record.

[Source](02_broken_access_control.py) | [OWASP Authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html)

### 3. Cryptographic Failures — Java

**Security Risk:** Unsalted MD5 hashes are fast to guess if a password database is stolen.

**Code Fix:** Replace MD5 with PBKDF2-HMAC-SHA256, a random salt, and 600,000 iterations.

**Explanation:** Repeated hashing slows password guessing. Different salts keep identical passwords from producing identical stored hashes. The iteration count, salt, and hash are saved together for later verification.

[Source](CryptographicFailure.java) | [OWASP Password Storage](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html)

### 4. Cryptographic Failures — Python

**Security Risk:** A single unsalted SHA-1 hash allows attackers to try password guesses quickly.

**Code Fix:** Use Python's PBKDF2 with SHA-256, a random salt, and 600,000 iterations.

**Explanation:** The saved value contains the count, salt, and hash. Verification repeats the calculation and uses a timing-resistant comparison. Basic format checks reject invalid records without adding a complicated storage system.

[Source](04_cryptographic_failure.py) | [OWASP Password Storage](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html)

### 5. SQL Injection — Java

**Security Risk:** Inserting input into SQL text can let a username change the query and expose other records.

**Code Fix:** Use a PreparedStatement with a question-mark placeholder and setString().

**Explanation:** Binding keeps input separate from SQL instructions. Only the username is selected, and try-with-resources closes the statement and results. A missing match returns null.

[Source](SQLInjection.java) | [OWASP SQL Injection Prevention](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html)

### 6. NoSQL Injection — JavaScript

**Security Risk:** Unexpected objects or operators in a username parameter could manipulate a MongoDB lookup.

**Code Fix:** Require a string of 3–32 letters, digits, or underscores before querying.

**Explanation:** Type checking rejects objects and arrays instead of trying to clean them. The query uses a fixed field, and the response exposes only a public username.

[Source](06_nosql_injection.js) | [OWASP NoSQL Security](https://cheatsheetseries.owasp.org/cheatsheets/NoSQL_Security_Cheat_Sheet.html)

### 7. Insecure Design — Python

**Security Risk:** Resetting passwords using only an email address allows account takeover.

**Code Fix:** Email a random token privately, store its hash, and expire it after 15 minutes.

**Explanation:** A conditional database update checks and consumes the account's token together, preventing simultaneous reuse. The replacement password uses salted PBKDF2. Reset requests receive the same public message whether the account exists or not.

[Source](07_insecure_design.py) | [OWASP Forgot Password](https://cheatsheetseries.owasp.org/cheatsheets/Forgot_Password_Cheat_Sheet.html)

### 8. Software and Data Integrity Failures — HTML

**Security Risk:** A modified external script could steal information or change page behavior.

**Code Fix:** Include integrity and crossorigin attributes with the local script's actual SHA-384 hash.

**Explanation:** The browser checks the script's bytes before execution and blocks a mismatch. The HTML and expected hash must also be protected; integrity checking does not prove the original script was harmless.

[Source](08_data_integrity.html) | [Script](integrity-demo.js) | [OWASP Third-Party JavaScript](https://cheatsheetseries.owasp.org/cheatsheets/Third_Party_Javascript_Management_Cheat_Sheet.html)

### 9. Server-Side Request Forgery — Python

**Security Risk:** Arbitrary URLs could make a server contact private services or internal administration pages.

**Code Fix:** Offer two fixed HTTPS destinations, disable redirects, and set a timeout.

**Explanation:** Users select a name instead of controlling the URL. Redirects cannot lead to an unapproved destination. Basic error handling reports request failures without exposing internal connection details.

[Source](09_ssrf.py) | [OWASP SSRF Prevention](https://cheatsheetseries.owasp.org/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.html)

### 10. Identification and Authentication Failures — Java

**Security Risk:** Storing plaintext passwords exposes usable credentials immediately after a database leak.

**Code Fix:** Verify the stored PBKDF2 hash using the shared method from Sample 3.

**Explanation:** The supplied password is hashed using the saved salt and iteration count. MessageDigest.isEqual provides a timing-resistant comparison. The application can verify credentials without storing the original password.

[Source](AuthenticationFailure.java) | [OWASP Authentication](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html)

## Dependencies

Web snippets assume existing Express/Mongoose/MongoDB or Flask/Flask-Login/Flask-SQLAlchemy applications. Authentication identities must come from trusted middleware. Java needs a JDK; SQL lookup needs JDBC, with caller-owned connections and private error handling. Python password hashing uses the standard library; SSRF uses Requests. Serve the HTML over local HTTP. Keep the script's LF line endings unchanged.

Reset assumes a transactional database, the documented User fields, and an existing private email function. Real deployment also requires secure email delivery, rate limiting, CSRF protection, HTTPS, session invalidation, and consistent response timing: a generic message alone cannot hide email-delivery delays. Approved SSRF domains and DNS must be trusted; network restrictions provide additional protection. These snippets require integration, not direct execution as applications.

## Conclusion

These corrections demonstrate ownership checks, safer password storage, input validation, and controlled resource access. Focused examples help explain each problem and its correction.

## References

- [OWASP Top 10:2021](https://top10.owasp.org/2021/)
- [OWASP Cheat Sheet Series](https://cheatsheetseries.owasp.org/)
