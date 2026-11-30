// Existing Express app and MongoDB connection; usernames are public here.
app.get('/user', async (req, res) => {
    const username = req.query.username;
    if (typeof username !== 'string' || username.length < 3 || username.length > 32
            || /[^A-Za-z0-9_]/.test(username)) {
        return res.status(400).json({ error: 'Invalid username' });
    }
    try {
        const user = await db.collection('users').findOne(
            { username }, { projection: { _id: 0, username: 1 } });
        if (!user) return res.status(404).json({ error: 'User not found' });
        res.json({ username: user.username });
    } catch (error) {
        res.status(500).json({ error: 'Unable to load user' });
    }
});
