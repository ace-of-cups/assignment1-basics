### Problem (unicode1) : Understanding Unicode

- What Unicode character does `chr(0)` return? 
  - It returns the string '\x00', this representing the null character.

- How does this character's string representation(`__repr__()`) differ from its printed representation?
  - The string representation displays the string itself ("'\\x00'"), not the character for which the unicode stands. 

- What happens when this character occurs in text? 
  - Printing the unicode for `chr(0)` doesn't print anything at is it as a null character, if we print `print(chr(0))` all we display is an empty string. 

### Problem (unicode2) : Unicode Encodings 

- What are some reasons to prefer training our tokenizer on UTF-8 byte strings, rather than UTF-16 or UTF-32? 
  - "One byte does not necessarily correspond to one unicode character!!" : The more bytes we use to encode our strings, the more information our tokenizer will have to work through, thereby extending computation costs. So far, UTF-8 will be our best alternative to save on this cost because characters with frequent occurences will be represented in single bytes. 

- Consider the following (incorrect) function, which is intended to decode a UTF-8 byte string into a Unicode string. Why is this function incorrect? Provide an example of an input byte string that yields incorrect results. ```def decode_utf8_bytes_to_str_wrong(bytestring: bytes):  
return "".join([bytes([b]).decode("utf-8") for b in bytestring])``` 
  - This function is incorrect because it attempts to decode each byte individually, however we know that an individual byte does not correspond an individual character. The function cannot handle characters represented in more than one byte(i.e. "ñ", "è", "ç", etc.), if any of these characters are encountered, or even something like an emoji, then the function will produce an error as the decoder will know what to do with a byte that represents only a part of the character. An example of input that provide incorrect result is "Feliz año nuevo!"

- Give a two-byte sequence that does not decode to any Unicode character(s)
  - Unicode uses a system of suffixes to determine which byte is leading and which bytes are the continuation of a Unicode character. Therefor, a sequence such as 11011111 11111111 would not decode, as all continuation bytes must begin with the suffix 10. 
