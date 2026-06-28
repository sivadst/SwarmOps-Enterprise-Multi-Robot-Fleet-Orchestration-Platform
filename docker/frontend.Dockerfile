FROM node:20-alpine

WORKDIR /app

# We'll rely on mounted volume or later copy for full source code
CMD ["npm", "run", "dev"]
