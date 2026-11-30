import java.sql.Connection;
import java.sql.PreparedStatement;
import java.sql.ResultSet;
import java.sql.SQLException;

public class SQLInjection {
    // The caller owns the connection and handles errors without exposing details.
    public static String findUsername(Connection connection, String username)
            throws SQLException {
        String sql = "SELECT username FROM users WHERE username = ?";
        try (PreparedStatement statement = connection.prepareStatement(sql)) {
            statement.setString(1, username);
            try (ResultSet results = statement.executeQuery()) {
                return results.next() ? results.getString("username") : null;
            }
        }
    }
}
