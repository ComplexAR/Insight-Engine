# Case 4 — Knight Capital, 1 August 2012 (United States)

Note for the reader: this account was written for a test of an analysis method. The narrator is a constructed role, not a real person. The events described are taken from the public record. Statements of what the narrator saw, heard or did not know are part of the construction.

## Account

I worked in technology operations at Knight Capital in Jersey City. I was at work on the morning of 1 August 2012. I was not a developer on the order router and I did not carry out the deployment.

Knight was one of the largest market makers in United States shares. It handled a large part of the orders that retail brokers sent to the market. Orders for execution on exchanges went through an automated router that we called SMARS. It took a parent order from another Knight system and sent child orders to the exchanges until the parent order was filled.

The New York Stock Exchange planned to start a Retail Liquidity Program on 1 August 2012. Approval for the exchange's programme came about a month before, so the time to prepare was short. Our developers wrote new code in SMARS so that Knight's customers could take part.

SMARS still contained old code for a function called Power Peg. I was told that it had not been used since 2003. It was designed to keep sending child orders until a parent order was filled, and another part of the system counted the shares filled and told it when to stop. I learned afterwards that the counting function had been moved to a different place in the code in 2005, and that the old code had not been retested after that. The new code for the retail programme reused the flag that had once switched Power Peg on. The intention was that the Power Peg code would be removed in the same release.

The new code was copied to the SMARS servers in stages from 27 July. There were eight servers. One technician did the copying. The code did not reach one of the eight. Nobody else checked the servers afterwards, and I am not aware of a written procedure that required a second person to check. I do not know whether the technician knew that one server had been missed.

On 1 August, from about 8:01 in the morning, an internal system sent emails that referred to SMARS and contained the words "Power Peg disabled". There were 97 of them before the market opened. They went to a group of staff. They were not designed as alerts, and as far as I know nobody treated them as a warning. I was on the list of one such group, and I did not read mine until later.

The market opened at 9:30. Orders for the retail programme arrived with the flag set. Seven servers handled them correctly. The eighth ran the old Power Peg code. It sent child orders without stopping, because nothing told it that the parent orders had been filled.

People on the trading and technology floors saw within minutes that something was wrong: volumes in some shares were far above normal and the exchange called us. We did not know the cause. There was no written procedure for an incident of this kind and no single control to stop the router from sending orders. In the first attempt to fix it, the new code was removed from the seven servers that had it, on the belief that the new code was at fault. That made things worse, because the flagged orders then triggered the old code on those servers as well. The router was stopped at about 10:15.

In about 45 minutes SMARS had received 212 parent orders and sent millions of child orders. There were more than 4 million executions in 154 shares, for more than 397 million shares. Knight was left holding a net long position of about $3.5 billion in 80 shares and a net short position of about $3.15 billion in 74 shares. The loss on closing those positions was more than $460 million.

The positions built up in an internal account used for errors. The system that monitored positions showed that account, but it relied on people to watch it and had no automatic limit that would stop trading. I was told that the firm's pre-trade limits were set for each customer's orders and did not apply to this account in a way that would have stopped the orders. I am not certain of the detail.

A rule of the Securities and Exchange Commission on market access had come into force in 2011. It requires a broker with access to the markets to have risk controls and supervisory procedures, and to review them each year, with a certification by the chief executive. I know that reviews were written and that the certification was signed. I do not know how the reviews were done.

There had been earlier incidents on a smaller scale. I remember discussion of one in which test data reached a live system. I do not know what was changed after it.

Within a week the firm took $400 million from a group of investors to survive, which left the existing shareholders with a small share of the company. In 2013 it merged with another firm. In October 2013 the Commission issued an order against the firm with a penalty of $12 million.
