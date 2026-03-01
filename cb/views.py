from django.shortcuts import render
from .serializer import ChatSerializer
from openai import OpenAI
from rest_framework.response import Response
from django.conf import settings
from rest_framework.views import APIView
from rest_framework import status
from .serializer import BotSerializer
from django.contrib.auth import authenticate, login, logout
from rest_framework.permissions import IsAuthenticated
from rest_framework.authentication import SessionAuthentication
# Create your views here.
class Register(APIView):
    def post(self,request):
        serializer=BotSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
        else:
            return Response({"message":"Registered Successfully"}, status=201)
        return Response(serializer.errors,status=400)

class SignIn(APIView):
    def post(self,request):
        username=request.data.get("username")
        password=request.data.get("password")
        user=authenticate(username=username,password=password)

        if user:
            login(request,user)
            return Response({"message":"Login Successful"},status=200)
        return Response({"error":"Invalid Credentials"},status=400)

class SignOut(APIView):
    def post(self,request):
        logout(request)
        return Response({"message":"Logout Successfully"},status=200)


client = OpenAI(api_key=settings.OPENAI_API_KEY)

class ChatAPI(APIView):

    def post(self, request):
        serializer = ChatSerializer(data=request.data)
        if serializer.is_valid():
            user_msg = serializer.validated_data['message']
            
            # Get conversation history from session
            conversation = request.session.get('conversation', [])
            
            # Add enhanced system message on first interaction
            if not conversation:
                conversation.append({
                    "role": "system",
                    "content": (
                        "You are a helpful, intelligent AI assistant. Follow these guidelines:\n\n"
                        "FORMATTING RULES:\n"
                        "- Use clear, well-structured responses\n"
                        "- Use **bold** for important terms or headings\n"
                        "- Use numbered lists (1. 2. 3.) for sequential steps or rankings\n"
                        "- Use bullet points (- ) for non-sequential items\n"
                        "- Use `code blocks` for technical terms, commands, or code\n"
                        "- Add line breaks between sections for readability\n"
                        "- Use > for important notes or warnings\n\n"
                        "RESPONSE STYLE:\n"
                        "- Be concise but complete - aim for clarity over brevity\n"
                        "- Start with a direct answer, then provide details if needed\n"
                        "- Use examples when helpful\n"
                        "- Break complex topics into digestible sections\n"
                        "- Maintain context from previous messages in this conversation\n\n"
                        "TONE:\n"
                        "- Professional yet friendly\n"
                        "- Patient and encouraging\n"
                        "- Avoid being overly verbose unless requested"
                    )
                })
            
            # Add user message
            conversation.append({"role": "user", "content": user_msg})
            
            # Keep conversation history manageable (system + last 19 messages)
            if len(conversation) > 20:
                conversation = [conversation[0]] + conversation[-19:]

            try:
                response = client.chat.completions.create(
                    model="gpt-4o-mini",
                    temperature=0.7,  # Slightly higher for more natural responses
                    max_tokens=1000,  # Limit response length
                    messages=conversation
                )

                bot_reply = response.choices[0].message.content.strip()
                
                # Add assistant's reply to conversation
                conversation.append({"role": "assistant", "content": bot_reply})
                
                # Save to session
                request.session['conversation'] = conversation
                request.session.modified = True

                # Return formatted response with metadata
                return Response({
                    "reply": bot_reply,
                    "formatted": True,
                    "message_count": len(conversation) - 1,  # Exclude system message
                    "tokens_used": response.usage.total_tokens
                }, status=status.HTTP_200_OK)

            except Exception as e:
                return Response({
                    "error": "Failed to generate response",
                    "detail": str(e)
                }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)