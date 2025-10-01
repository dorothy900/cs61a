import java.awt.*;
import java.awt.event.*;
import java.applet.*;
import java.net.*;
import java.io.*;
public class DogApplet extends Applet
{@Override
public void init()
{ super.init();
    setLayout(null);
    resize(544,409);
    answer = new Button("Answer Server");
    AnswerListener answerlistener = new AnswerListener();
    answer.addActionListener(answerlistener);
    answer.setBounds(173,195,106,22);
    add(answer);
    reset = new Button("Reset");
    reset.addActionListener(new ResetListener());
    reset.setBounds(406,371,60,23);
    add(reset);
    label1 = new Label("From Server");
    label1.setBounds(30,65,115,24);
    add(label1);
    label2 = new Label("Your Reply");
    label2.setBounds(30,157,103,25);
    add(label2);
    label3 = new Label("Server's Judgement");
    label3.setBounds(30,268,133,23);
    add(label3);
    label4 = new Label("Are you a dog? Answer the following question.");
    label4.setBounds(56,12,407,24);
    add(label4);
    fromServer = new TextField();
    fromServer.setEditable(false);
    fromServer.setBounds(172,67,343,36);
    add(fromServer);
    fromServer.setEnabled(false);
    judgementFromServer = new TextField();
    judgementFromServer.setEditable(false);
    judgementFromServer.setBounds(172,261,343,36);
    add(judgementFromServer);
    judgementFromServer.setEnabled(false);
    userReply = new TextField();
    userReply.addActionListener(answerlistener);
    userReply.setBounds(172,150,343,36);
    add(userReply);
    setVisible(true);
// Get the first question from the server.
    firstQuestion();
}
    void firstQuestion()
    { try
    { if(sock != null) sock.close();
        getServerQuestion();
    }
    catch(IOException e)
    { fromServer.setText("Sorry, IO Error: " + e);
    }
    }
    void getServerQuestion() throws IOException
    { sock = new Socket(host, port);
// Get I/O streams fromServer the socket
        dis = new BufferedReader(new InputStreamReader( sock.getInputStream() ));
        dat = new PrintStream( sock.getOutputStream() );
        judgementFromServer.setText("");
        String questionFromServer = dis.readLine();
        fromServer.setText(questionFromServer);
    }
    private class AnswerListener implements ActionListener
    { public void actionPerformed(ActionEvent e)
    { String user = userReply.getText();
        dat.println(user);
        try
        { String judgement = dis.readLine();
            fromServer.setText("");
            judgementFromServer.setText(judgement);
            sock.close();
        }
        catch(IOException exc)
        { fromServer.setText("Sorry, IO Error: " + e);
        }
        sock = null;
    }
    }
    private class ResetListener implements ActionListener
    { public void actionPerformed(ActionEvent e)
    { try
    { if(sock == null){ getServerQuestion();}
    }
    catch(IOException exc)
    { fromServer.setText("Sorry, IO Error: " + e);
    }
    }
    }
    private class WindowCloser extends WindowAdapter
    { public void windowClosing(WindowEvent e)
    { System.exit(0);
    }
    }
    private String host = "localhost";
    private int port = 4444;
    private Button answer;
    private Button reset;
    private Label label1;
    private Label label2;
    private Label label3;
    private Label label4;
    private TextField fromServer;
    private TextField judgementFromServer;
    private TextField userReply;
    private Socket sock = null;
    private BufferedReader dis;
    private PrintStream dat;
}