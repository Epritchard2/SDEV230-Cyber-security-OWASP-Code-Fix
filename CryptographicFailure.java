import java.security.GeneralSecurityException;
import java.security.SecureRandom;
import java.util.Base64;
import javax.crypto.SecretKeyFactory;
import javax.crypto.spec.PBEKeySpec;

public class CryptographicFailure {
    public static final int ITERATIONS = 600_000;

    public static String hashPassword(char[] password) throws GeneralSecurityException {
        if (password == null || password.length == 0 || password.length > 1024) {
            throw new IllegalArgumentException("Password must contain 1-1024 characters");
        }
        byte[] salt = new byte[16];
        new SecureRandom().nextBytes(salt);
        byte[] hash = deriveHash(password, salt, ITERATIONS);
        // Store the iteration count, salt and hash together.
        return ITERATIONS + "$" + Base64.getEncoder().encodeToString(salt)
            + "$" + Base64.getEncoder().encodeToString(hash);
    }

    public static byte[] deriveHash(char[] password, byte[] salt, int iterations)
            throws GeneralSecurityException {
        PBEKeySpec key = new PBEKeySpec(password, salt, iterations, 256);
        try {
            return SecretKeyFactory.getInstance("PBKDF2WithHmacSHA256")
                .generateSecret(key).getEncoded();
        } finally {
            key.clearPassword();
        }
    }
}
