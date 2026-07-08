from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

db = SQLAlchemy()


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

    # Un usuario puede crear muchas publicaciones
    posts: Mapped[list["Post"]] = relationship(
        back_populates="user"
    )

    # Un usuario puede escribir muchos comentarios
    comments: Mapped[list["Comment"]] = relationship(
        back_populates="user"
    )

    # Un usuario puede tener muchos favoritos
    favorites: Mapped[list["Favorite"]] = relationship(
        back_populates="user"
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

    # Autor de la publicación
    user: Mapped["User"] = relationship(
        back_populates="posts"
    )

    # Comentarios de la publicación
    comments: Mapped[list["Comment"]] = relationship(
        back_populates="post"
    )

    # Usuarios que marcaron esta publicación como favorita
    favorites: Mapped[list["Favorite"]] = relationship(
        back_populates="post"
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


class Favorite(db.Model):
    __tablename__ = "favorite"

    id: Mapped[int] = mapped_column(primary_key=True)

    user_id: Mapped[int] = mapped_column(
        ForeignKey("user.id"),
        nullable=False
    )

    post_id: Mapped[int] = mapped_column(
        ForeignKey("post.id"),
        nullable=False
    )

    # Usuario que marcó el favorito
    user: Mapped["User"] = relationship(
        back_populates="favorites"
    )

    # Publicación marcada como favorita
    post: Mapped["Post"] = relationship(
        back_populates="favorites"
    )