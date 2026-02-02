const axios = require('axios');

async function test() {
  const token = 't-g10422bD5CVMRCQLZJX4Z7S7ESC46SYXSWWBQCWC';
  const messageId = 'om_x100b57353df78cacb24e5c04fcfa7ec';
  
  // 回复消息
  const payload = {
    msg_type: 'text',
    content: JSON.stringify({ text: '测试回复消息' })
  };

  try {
    const res = await axios.post(
      `https://open.feishu.cn/open-apis/im/v1/messages/${messageId}/reply`,
      payload,
      {
        headers: { 
          'Authorization': `Bearer ${token}`,
          'Content-Type': 'application/json' 
        }
      }
    );
    console.log('✅ 成功！消息ID:', res.data.data?.message_id);
  } catch (e) {
    console.error('❌ 失败:', e.response?.data || e.message);
  }
}

test();
