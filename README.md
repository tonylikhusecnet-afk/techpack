# techpack

1. docker-compose up --build
2. curl -X POST "http://localhost:8000/api/v1/translate" \
     -H "accept: image/png" \
     -H "Content-Type: multipart/form-data" \
     -F "file=@techpack_img.png" \
     --output translated_output.png
3. Output image is translated_output.png

