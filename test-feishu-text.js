const axios = require('axios');
const APP_ID = 'cli_a9f5d04531b81bd6';
const APP_SECRET = 'WNZr6VIGwwIgqOdp12nvPbytQOb1L0yb';
const RECIPIENT_USER_ID = 'ou_393c62a8dffc35ee355dd644f1dcd535';

async function getToken() {
  const res = await axios.post('https://open.feishu.cn/open-apis/auth/v3/tenant_access_token/internal', {
    app_id: APP_ID, app_secret: APP_SECRET
  });
  return res.data.tenant_access_token;
}

async function sendText(token) {
  const payload = {
    receive_id_type: 'open_id',
    msg_type: 'text',
    content: JSON.stringify({ text: '测试普通文本消息 #标题# **加粗**' })
  };

  const res = await axios.post(
    `https://open.feishu.cn/open-apis/im/v1/messages?receive_id_type=open_id`,
    payload,
    { headers: { 'Authorization': `Bearer ${token}`, 'Content-Type': 'application/json' } }
  );
  return res.data;
}

async function main() {
  const token = await getToken();
  const result = await sendText(token);
  console.log('✅ 发送成功，消息ID:', result.data.message_id);
}

main();
