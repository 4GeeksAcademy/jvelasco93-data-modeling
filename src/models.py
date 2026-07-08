from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

db = SQLAlchemy()


favorite_table = db.Table(
    "favorite_table",
    db.Column("user_id", db.ForeignKey("user.id"), primary_key=True),
    db.Column("post_id", db.ForeignKey("post.id"), primary_key=True),
)


class User(db.Model):
    __tablename__ = "user"

    id: Mapped[int] = mapped_column(primary_key=True)

    username: Mapped[str] = mapped_column(
        String(120),
        unique=True,
        nullable=False
    )

    email: Mapped[str] = mapped_column(
        String(120),
        unique=True,
        nullable=False
    )

    password: Mapped[str] = mapped_column(
        String(255),
        nullable=False
    )

    # Publicaciones creadas por el usuario
    posts: Mapped[list["Post"]] = relationship(
        back_populates="user"
    )

    # Comentarios escritos por el usuario
    comments: Mapped[list["Comment"]] = relationship(
        back_populates="user"
    )

    # Publicaciones favoritas del usuario
    favorite_posts: Mapped[list["Post"]] = relationship(
        secondary=favorite_table,
        back_populates="favorite_users"
    )




class Post(db.Model):
    __tablename__ = "post"

    id: Mapped[int] = mapped_column(primary_key=True)

    media_type: Mapped[str] = mapped_column(
        String(20),
        nullable=False
    )

    url: Mapped[str] = mapped_column(
        String(255),
        nullable=False
    )

    description: Mapped[str] = mapped_column(
        String(500),
        nullable=False
    )

    user_id: Mapped[int] = mapped_column(
        ForeignKey("user.id"),
        nullable=False
    )

    # Usuario que creó la publicación
    user: Mapped["User"] = relationship(
        back_populates="posts"
    )

    # Comentarios de la publicación
    comments: Mapped[list["Comment"]] = relationship(
        back_populates="post"
    )

    # Usuarios que marcaron esta publicación como favorita
    favorite_users: Mapped[list["User"]] = relationship(
        secondary=favorite_table,
        back_populates="favorite_posts"
    )




class Comment(db.Model):
    __tablename__ = "comment"

    id: Mapped[int] = mapped_column(primary_key=True)

    comment_text: Mapped[str] = mapped_column(
        String(500),
        nullable=False
    )

    user_id: Mapped[int] = mapped_column(
        ForeignKey("user.id"),
        nullable=False
    )

    post_id: Mapped[int] = mapped_column(
        ForeignKey("post.id"),
        nullable=False
    )

    # Usuario que escribió el comentario
    user: Mapped["User"] = relationship(
        back_populates="comments"
    )

    # Publicación comentada
    post: Mapped["Post"] = relationship(
        back_populates="comments"
    )
