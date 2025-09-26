import java.io.*;
import java.net.*;
public class ThreadedDogServer
{ public static void main(String a[]) throws IOException
{ int port = 4444;
    Socket sock = null;
    ServerSocket servsock = new ServerSocket(port);
    while (true)
    { // wait for the next client connection
        sock=servsock.accept();
// Create the new thread and hand it the socket. Then start it.
        new ClientHandler(sock).start();
    }
}
    private static class ClientHandler extends Thread
    { ClientHandler(Socket client)
    { this.client = client;
    }
        public void run()
        { // Get I/O streams from the client
            try
            { PrintStream out = new PrintStream( client.getOutputStream() );
                BufferedReader in = new BufferedReader(new
                        InputStreamReader( client.getInputStream()));
                String query = "If you met me would you shake my hand, or sniff it?";
                // Send our query
                out.println(query); out.flush();
// get the reply
                String reply = in.readLine();
                if (reply.indexOf("sniff") > -1)
                { System.out.println("On the Internet I know this is a DOG!");
                    out.println("You're a dog.");
                }
                else
                { System.out.println("Probably a person or an AI experiment");
                    out.println("You're a person or something.");
                }
                out.flush();
// Close this connection
                client.close();
            }
            catch(IOException e)
            { System.out.println("Missed client.");
                e.printStackTrace();
            }
        }
        private Socket client = null;
    }
}
