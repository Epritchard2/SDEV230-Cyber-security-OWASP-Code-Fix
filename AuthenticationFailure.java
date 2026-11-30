import java.security.GeneralSecurityException;
import java.security.MessageDigest;
import java.util.Base64;

public class AuthenticationFailure {
    public static boolean verifyPassword(char[] password, String stored)
            throws GeneralSecurityException {
        if (password == null || password.length == 0 || password.length > 1024
                || stored == null) return false;
        try {
            String[] parts = stored.split("\\$", -1);
            if (parts.length != 3) return false;
            int iterations = Integer.parseInt(parts[0]);
            byte[] salt = Base64.getDecoder().decode(parts[1]);
            byte[] expected = Base64.getDecoder().decode(parts[2]);
            if (iterations < 600_000 || iterations > 2_000_000
                    || salt.length != 16 || expected.length != 32) return false;
            byte[] actual = CryptographicFailure.deriveHash(password, salt, iterations);
            return MessageDigest.isEqual(expected, actual);
        } catch (IllegalArgumentException error) {
            return false;
        }
    }
}
