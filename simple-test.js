const axios = require('axios');

async function test() {
  // 1. 获取token
  const tokenRes = await axios.post('https://open.feishu.cn/open-apis/auth/v3/tenant_access_token/internal', {
    app_id: 'cli_a9f5d04531b81bd6',
    app_secret: 'WNZr6VIGwwIgqOdp12nvPbytQOb1L0yb'
  });
  console.log('Token:', tokenRes.data.tenant_access_token?.substring(0, 20) + '...');
  
  // 2. 获取用户open_id
  const userRes = await axios.get('https://open.feishu.cn/open-apis/user/v1/batch_get_id?emails=["berryxia@qq.com"]', {
    headers: { 'Authorization': `Bearer ${tokenRes.data.tenant_access_token}` }
  });
  console.log('User info:', JSON.stringify(userRes.data, null, 2));
}

test().catch(console.error);
