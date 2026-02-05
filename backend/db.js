

import pkg from "pg";
const { Pool } = pkg;

const pool = new Pool({
  host: process.env.DB_HOST || "localhost",
  port: process.env.DB_PORT || 5432,
  user: process.env.DB_USER || "robotech_user",
  password: process.env.DB_PASSWORD,
  database: process.env.DB_NAME || "robotech_db",
});

export default pool;
