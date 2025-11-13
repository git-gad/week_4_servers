from fastapi import FastAPI
import json
from pydantic import BaseModel
import ciphers
import json_manager

app = FastAPI()

@app.get('/test')
async def greeting():
    return {'msg': 'hi from test'}

@app.get('/test/{name}')
async def save_name(name):
    with open('names.txt', 'a') as f:
        f.write(f'{name}\n')
    return {'msg': 'saved user'}

class CaesarCipherData(BaseModel):
    text: str
    offset: int
    mode: str
    
class FenceCipherData(BaseModel):
    text: str
    key: int

@app.post('/caesar')
async def caesar_cipher(posted_data: CaesarCipherData):
    data = posted_data.model_dump()
    if data['mode'] == 'encrypt':
        encrypted_text = ciphers.caesar(data['text'], data['offset'])
        response = {'encrypted text': encrypted_text}
        return response
    elif data['mode'] == 'decrypt':
        decrypted_text = ciphers.caesar(data['text'], 26 - data['offset'])
        response = {'decrypted text': decrypted_text}
        return response
    
@app.get('/fence/encrypt/')
async def fence_encrypt(text: str = None, key: int = None):
    encrypted_text = ciphers.encryptRailFence(text, int(key))
    response = {'encrypted text': encrypted_text}
    return response

@app.post('/fence/decrypt')
async def fence_decrypt(posted_data: FenceCipherData):
    data = posted_data.model_dump()
    decrypted_text = ciphers.decryptRailFence(data['text'], data['key'])
    response = {'decrypted text': decrypted_text}
    return response