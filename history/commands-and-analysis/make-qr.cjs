const QRCode=require('./tooling/node_modules/qrcode');
const path=require('path');
const tag=(id,s)=>id+String(s.length).padStart(2,'0')+s;
let payload='000201010212'+tag('38',tag('00','A000000727')+tag('01',tag('00','970415')+tag('01','103882948478'))+tag('02','QRIBFTTA'))+'5303704'+tag('54','1000000')+'5802VN'+tag('62',tag('08','Truy thu dang tin T11 DB0123'))+'6304';
let crc=0xffff;for(const ch of Buffer.from(payload)){crc^=ch<<8;for(let i=0;i<8;i++)crc=((crc&0x8000)?(crc<<1)^0x1021:crc<<1)&65535;}
payload+=crc.toString(16).toUpperCase().padStart(4,'0');
QRCode.toFile(path.resolve(__dirname,'../outputs/srt-hyperframes/assets/payment-qr.svg'),payload,{type:'svg',errorCorrectionLevel:'M',margin:3,color:{dark:'#102549',light:'#FFFFFF'}}).then(()=>console.log('VietQR SVG written'));
