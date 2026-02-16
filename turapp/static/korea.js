const BOT_TOKEN = '8574949880:AAGPOKQNbXcOLgs3xexepeiFsZC9KorbYDU';
const CHAT_ID = '1976131803';

document.getElementById('simpleForm').addEventListener('submit', async function(e) {
    e.preventDefault();
    
    const btn = document.getElementById('sendBtn');
    const resultDiv = document.getElementById('result');
    
    btn.disabled = true;
    btn.textContent = 'Отправка...';
    
    const name = document.getElementById('name').value;
    const phone = document.getElementById('phone').value;
    const method = document.getElementById('method').value;
    
    const message = `Новая заявка\n\n Имя: ${name}\n  Телефон: ${phone}\n Способ: ${method}`;
    
    try {
        const response = await fetch(`https://api.telegram.org/bot${BOT_TOKEN}/sendMessage`, {
            method: 'POST',
            headers: {'Content-Type': 'application/json'},
            body: JSON.stringify({
                chat_id: CHAT_ID,
                text: message
            })
        });
        
        const data = await response.json();
        
        if (data.ok) {
            resultDiv.innerHTML = 'Отправлено!';
            resultDiv.style.color = 'green';
            document.getElementById('simpleForm').reset();
        } else {
            resultDiv.innerHTML = 'Ошибка: ' + data.description;
            resultDiv.style.color = 'red';
        }
    } catch (error) {
        resultDiv.innerHTML = 'Ошибка соединения';
        resultDiv.style.color = 'red';
    }
    
    btn.disabled = false;
    btn.textContent = 'Отправить';
    
    setTimeout(() => {
        resultDiv.innerHTML = '';
    }, 3000);
});