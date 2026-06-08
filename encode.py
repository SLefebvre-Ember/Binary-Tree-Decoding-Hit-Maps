debug = False

def encode_event(data):
    dataStream = ""
    dataStream = findHits(data)
    #print("Data Stream:", dataStream)
    #print("Binary Tree (dummy value):", binarytree)
    compressed_data = bitReplace(dataStream)
    #print("Compressed Data:", compressed_data)
    if debug:
        print("Original Data:", data)
        print("Data Stream:", dataStream)
        print("Compressed Data:", compressed_data)
    return compressed_data

def breakInHalf(data):
    mid = len(data) // 2

    return [data[:mid], data[mid:]]

def findHits(data):
    parts = breakInHalf(data)
    encode = ""
    halves = []
    infiniteLoop = 0
    while len(parts[0]) > 0:
        infiniteLoop += 1
        for part in parts:
            if "1" in part:
                encode += "1"
                halves += breakInHalf(part)
            else:
                encode += "0"
        if infiniteLoop > 50:
            print("loop stop")
            break
        parts = halves
        halves = []
        if debug:
            print(halves)
            print(encode, parts)

    return encode
    

"""
Dud function. Recursively checked everything and would get correct node data but I couldn't get it to build the datastream how I wanted it to
"""


# def create_binary_tree(data, dataStream):
#     # Base case: if the data has only two elements, return it as a leaf node
#     leftHit = 0
#     rightHit = 0
#     left_subtree = ""
#     right_subtree = ""
#     returnedStream = ""
#     if len(data) == 2:
#         node = f"{data[0]}{data[1]}"
#         if node != "00":
#             dataStream += node
#         return f"{data[0]}{data[1]}", dataStream
#     # Recursive case: split the data and create left and right subtrees
#     nodeData = "0" # it should not remain this 
#     mid = len(data) // 2
#     #print("Mid:", mid)
#     #print("Data:", data)
#     for i in range(0,mid):
#         #print("first half iterating")
#         if data[i] == "1":
#             nodeData = "1"
#             #print("Node Data:", nodeData)
#             leftHit = 1
#             break
#     for i in range(mid, len(data)):
#         #print("second half iterating")
#         if data[i] == "1":
#             nodeData += "1"
#             #print("Node Data:", nodeData)
#             rightHit = 1
#             break
#     if len(nodeData) == 1:
#         nodeData += "0"
#     if nodeData != "00":
#         dataStream += nodeData
#     #print("Data String:", dataStream)

#     #print("Node Data:", nodeData)
#     if leftHit == 1:
#         left_subtree, dataStream = create_binary_tree(data[:mid], dataStream)
#     if rightHit == 1:
#         right_subtree, dataStream = create_binary_tree(data[mid:], dataStream)
#     while (len(left_subtree) >= 2 or len(right_subtree) >= 2):
#         returnedStream = left_subtree[0:2] + right_subtree[0:2]
#         left_subtree = left_subtree[2:]
#         right_subtree = right_subtree[2:]
#     returnedStream = left_subtree + right_subtree
#     return returnedStream, dataStream


def bitReplace(encodedStr):
    finalencodedStr = ""
    i = 0
    while i < len(encodedStr):
        if i < len(encodedStr) - 1 and encodedStr[i:i+2] == "01":
            finalencodedStr += "0"
            i += 2
            #print("Replaced 01 with 0")
        else:
            finalencodedStr += encodedStr[i:i+2]
            i += 2
        #print("Final Encoded String:", finalencodedStr)
    return finalencodedStr



"""
decode time
Step 1: undo the bit swap
Step 2: reconstruct the data from the node structure
"""

def bitUndo(encodedStr):
    finalencodedStr = ""
    i = 0
    #print("Encoded String:", encodedStr)
    while i < len(encodedStr):
        #print("index:", i, encodedStr[i:i+2])
        if encodedStr[i] == "0" and (i < len(encodedStr)-1):
            finalencodedStr += "01"
            i += 1
        else:
            finalencodedStr += encodedStr[i:i+2]
            i += 2
        #print("Final Encoded String:", i, finalencodedStr)
    if len(finalencodedStr)%2 != 0 and finalencodedStr[-1] == "0":
        finalencodedStr += "1"
    if debug:
        print("bitReverted:", finalencodedStr)
    if len(finalencodedStr) % 2 != 0:
        print("ERROR: MISMATCHED AND UNPAIRED GO BACK")
    return finalencodedStr

def decode_binary_tree(encoded_data):
    branchesCount = len(encoded_data) // 2
    #print(encoded_data.find("1"))
    finalencodedStr = encoded_data[0:2]
    remainingEncoding = encoded_data[2:]
    decodeIndex = 0
    while len(remainingEncoding) > 0:
        while decodeIndex < len(finalencodedStr):
            #print("index:", decodeIndex, finalencodedStr[decodeIndex:decodeIndex+1])
            if finalencodedStr[decodeIndex:decodeIndex+1] == "0":
                finalencodedStr = finalencodedStr[:decodeIndex] + "00" + finalencodedStr[decodeIndex+1:]
            if finalencodedStr[decodeIndex:decodeIndex+1] == "1":
                finalencodedStr = finalencodedStr[:decodeIndex] + remainingEncoding[0:2] + finalencodedStr[decodeIndex+1:]
                #print("finalencodedStr:", finalencodedStr, remainingEncoding[0:2])
                remainingEncoding = remainingEncoding[2:]
            decodeIndex += 2
        if decodeIndex >= len(finalencodedStr):
            decodeIndex = decodeIndex % len(finalencodedStr)

        #print("curr finalencodedStr:", remainingEncoding[0:2], finalencodedStr, remainingEncoding)
    if debug:
        print("Final Encoded String:", finalencodedStr)
    return finalencodedStr

def decode_event(encoded_data):
    revertedBits = bitUndo(encoded_data)
    event_data = decode_binary_tree(revertedBits)
    return event_data


# Test Cases

test_data = ["00010010", "1100000011000000", "1100000011000001", "0000000000000001", "0000000000000010", "0000000000000100", "0000000000001000", "0000000000010000", "0000000000100000", "0000000001000000", "0000000010000000", "0000000100000000", "0000001000000000", "0000010000000000", "0000100000000000", "0001000000000000", "0010000000000000", "0100000000000000", "1000000000000000"]
passed = 0
for data in test_data:
    encodedDecoded = decode_event(encode_event(data))
    print(f"     {data}:", encodedDecoded, "Match:", encodedDecoded == data)
    if encodedDecoded == data:
        passed += 1
print(f"Passed {passed} out of {len(test_data)} test cases.")



#print("     00010010:", decode_event(encode_event("00010010")))
#print("     1100000011000000:", decode_event(encode_event("1100000011000000")))
# print("     1100000011000001:", decode_event(encode_event("1100000011000001")))
# print("     0000000000000000:", decode_event(encode_event("0000000000000000")))
# print("     0000000000000001:", decode_event(encode_event("0000000000000001")))
# print("     0000000000000010:", decode_event(encode_event("0000000000000010")))
# print("     0000000000000100:", decode_event(encode_event("0000000000000100")))
# print("     0000000000001000:", decode_event(encode_event("0000000000001000")))
# print("     0000000000010000:", decode_event(encode_event("0000000000010000")))
# print("     0000000000100000:", decode_event(encode_event("0000000000100000")))
# print("     0000000001000000:", decode_event(encode_event("0000000001000000")))
# print("     0000000010000000:", decode_event(encode_event("0000000010000000")))
# print("     0000000100000000:", decode_event(encode_event("0000000100000000")))
# print("     0000001000000000:", decode_event(encode_event("0000001000000000")))
# print("     0000010000000000:", decode_event(encode_event("0000010000000000")))
# print("     0000100000000000:", decode_event(encode_event("0000100000000000")))
# print("     0001000000000000:", decode_event(encode_event("0001000000000000")))
# print("     0010000000000000:", decode_event(encode_event("0010000000000000")))
# print("     0100000000000000:", decode_event(encode_event("0100000000000000")))
# print("     1000000000000000:", decode_event(encode_event("1000000000000000")))