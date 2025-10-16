# API — Auth
L'authentification API se fait par token Bearer. Le scope `files:write` permet l'upload. Les webhooks utilisent une signature HMAC-SHA256 avec un secret par endpoint.
