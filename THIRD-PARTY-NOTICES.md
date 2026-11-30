# Nguồn tài nguyên

Repo private dùng cho chuyển máy của chủ dự án; không xác lập quyền phát hành lại các tài nguyên bên thứ ba.

- Earshot: https://github.com/Leonxlnx/earshot, MIT, runtime và LICENSE trong vendor/earshot; commit ghi trong earshot-source.json. 922 MP3 demo lấy từ https://leonxlnx.github.io/earshot-site/; URL/hash/duration trong public/earshot-previews.json. Preview có thể ngắn hơn WAV sinh đầy đủ.
- HyperFrames: https://github.com/heygen-com/hyperframes, Apache-2.0; CLI 0.9.102, commit nguồn ghi trong vendor/hyperframes-source.json. Các skill giữ nguyên tài liệu và nguồn. CLI/dependencies sẽ tải qua npm, không kèm node_modules.
- Threads: bản local của dự án https://github.com/tamhihihi/threadviral-ver2 (đường dẫn lịch sử có trong HANDOFF). 134 SFX preview giữ origin/hash/metadata theo vendor/threads/assets/library/resources-manifest.json. Bản quyền riêng của từng sound chưa được xác minh độc lập; không coi toàn thư viện là tự sáng tác.
- Các font theo LICENSE/OFL trong thư mục assets/skill tương ứng. Không loại bỏ license khi dùng lại.
- Style tham chiếu https://www.youtube.com/watch?v=SvyIRniPj-Q chỉ được ghi bằng phân tích; không đóng gói video/audio nguồn YouTube.
- Code, video và voice SRT/BYUS là file chủ dự án cung cấp/tạo trong chat; bản ghi admin 446MB lưu Release private, không publish website.
