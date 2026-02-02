const axios = require('axios');

async function test() {
  const token = 't-g10422bD5CVMRCQLZJX4Z7S7ESC46SYXSWWBQCWC';
  
  // 1. 看看最近的消息（获取chat_id）
  try {
    const msgs = await axios.get('https://open.feishu.cn/open-apis/im/v1/messages?container_id_type=chat&count=1', {
      headers: { 'Authorization': `Bearer ${token}` }
    });
    console.log('Recent messages:', JSON.stringify(msgs.data, null, 2));
  } catch (e) {
    console.error('Get messages error:', e.response?.data || e.message);
  }
}

test();
