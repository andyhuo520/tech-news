const axios = require('axios');

async function test() {
  const token = 't-g10422bD5CVMRCQLZJX4Z7S7ESC46SYXSWWBQCWC';
  const messageId = 'om_x100b5735a75da0a4b3b2685b48bd505';
  
  const payload = {
    msg_type: 'interactive',
    content: JSON.stringify({ text: '机票查询结果' }),
    card: JSON.stringify({
      header: {
        title: {
          tag: 'plain_text',
          content: '机票查询结果'
        }
      },
      elements: [
        {
          tag: 'markdown',
          content: '# 测试标题\n这是一个**粗体**的测试。\n- 项目1\n- 项目2'
        }
      ]
    })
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
    console.log('✅ 卡片消息发送成功！消息ID:', res.data.data?.message_id);
  } catch (e) {
    console.error('❌ 失败:', JSON.stringify(e.response?.data, null, 2));
  }
}

test();
