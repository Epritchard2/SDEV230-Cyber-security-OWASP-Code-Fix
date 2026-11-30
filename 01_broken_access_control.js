
app.get('/profile/:userId', async (req, res) => {
    res.set('Cache-Control', 'no-store');
    if (!req.user || !req.user.id) {
        return res.status(401).json({ error: 'Please sign in' });
    }
    if (req.params.userId !== String(req.user.id)) {
        return res.status(403).json({ error: 'Access denied' });
    }
    try {
        const user = await User.findById(req.user.id).select('_id username');
        if (!user) return res.status(404).json({ error: 'Profile not found' });
        res.json({ id: String(user._id), username: user.username });
    } catch (error) {
        res.status(500).json({ error: 'Unable to load profile' });
    }
});
